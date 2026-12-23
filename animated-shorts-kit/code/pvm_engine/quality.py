"""One inspection ledger combining shot gates, geometry and decoded video."""
from .schema import load_json,save_json
from .direction import need

# A gate supplies supporting measurements, never an automatic aesthetic verdict.
ROWS="""1|2|Điểm sáng trên đầu và áo
2|7|Ánh sáng và bóng thay đổi theo vị trí
3|2|Quần áo bám thân khi xoay
4|2|Viền và nét mặt riêng từng vai
5|1,6|Mặt đất, bóng chân và tiếp xúc tay
6|3,5|Khung mặt, kích thước và khoảng trống chữ
7|2,6|Khớp, trượt chân và vật xuyên nhau
8|6|Lấy đà, hành động, hạ lực
9|6|Phản ứng qua lại giữa các vai
10|6|Nhịp nghỉ riêng và độ rung
11|8|Nét mặt phối hợp dáng người
12|8|Phản ứng môi trường theo hành động
13|5|Đường máy, đổi hướng và tốc độ zoom
13a|5|Lý do chọn góc máy
13b|1,6|Trọng lượng, quán tính và cầm nắm
14||Mức chuyển động mỗi nửa giây và giây
15||Thay đổi điểm chú ý
16|9|Bảng màu theo vật liệu
17|4|Chiều sâu và sương
18|7|Bóng đổ và góc khuất
19|7|Đèn và vùng sáng cục bộ
20|4|Cấu trúc và chi tiết bề mặt
21|4|Đạo cụ nhỏ đúng ngữ cảnh
22|4|Cảnh ngoài trời
23|5|Khả năng nhận diện vật chính
24||Lời kể
24a||Hiểu được hành động khi tắt tiếng
24b||Mục đích của từng nhịp và hiệu ứng
25||Điểm nối vòng
26|9|Đối chiếu từng khung với mẫu nếu có
27||Đọc chuyển động trên dải ảnh""".splitlines()

def ledger(folder,plan,report,motion=None):
    scenes=[]
    findings=[]
    for s,rec in zip(plan['scenes'],report['scenes'],strict=True):
        sid=s['id']
        root=folder/sid
        flags=[]
        if 'antigravity' not in s and not s.get('exhibit'):
            data=load_json(root/'contacts.json')
            need(data and rec.get('contact_frames')==data['frames']==s['frames'],'Missing contact evidence '+sid)
            need(len(data['plants'])==len(s.get('plant',[])),'Missing plant results')
            if not data['ok']:report['ok']=False
            for item in data['issues']:
                flags.append(dict(kind=item['issue'],first=item['first'],last=item['last'],worst=item['worst'],
                    action='Check clearance',blocking=item['blocking']))
            for item in data['plants']:
                if not item['ok']:
                    flags.append(dict(kind='foot_contact',first=item['rule']['first'],last=item['rule']['last'],
                                      worst=item['worst'],action='Correct floor or plant interval',blocking=True))
        perf=load_json(root/'performance.json',{})
        for event in perf.get('camera',{}).get('review',[]):
            f=event['frame']
            flags.append(dict(kind='camera_'+event['kind'],first=f,last=f,worst=f,action='Inspect camera curve',blocking=False))
        if perf.get('feet_state')=='REVIEW':
            f=perf['worst']
            flags.append(dict(kind='screen_slip',first=f,last=f,worst=f,action='Inspect heel and toe',blocking=False))
        for item in flags:
            for key in ('first','last','worst'):item[key]+=s['start']
            item['scene']=sid
        findings.extend(flags)
        picture=[x for x in motion['review'] if x['scene']==sid] if motion else []
        for x in picture:
            kind=x['kind']
            action=('Check acting and holds' if kind in ('quiet','quiet_hook','still') else
                    'Check background tracking' if kind=='camera_uncertain' else 'Check spline, whip or impact')
            findings.append(dict(x,action=action,blocking=False))
        rows=[]
        for row in ROWS:
            key,groups,label=row.split('|')
            checks={k:v for k,v in rec['status'].items() if k.split('_')[0][1:] in groups.split(',')}
            state='MANUAL'
            if key=='24' or (key=='25' and not plan.get('loop')) or (key=='22' and s.get('world')=='workshop'):
                state='NOT_APPLICABLE'
            if key in ('13','14','27') and not motion:state='PENDING_VIDEO'
            if key in ('5','7','13b') and any(not x['kind'].startswith('camera_') for x in flags):state='REVIEW'
            if key=='13' and any(x['kind'].startswith('camera_') for x in flags):state='REVIEW'
            if key=='13' and any(x['kind'] not in ('quiet','quiet_hook','still') for x in picture):state='REVIEW'
            if key=='14' and any(x['kind'] in ('quiet','quiet_hook','still') for x in picture):state='REVIEW'
            if 'FAIL' in checks.values() or (key in ('5','7','13b') and any(x['blocking'] for x in flags)):state='FAIL'
            rows.append(dict(id=key,topic=label,state=state,measurements=checks))
        scenes.append(dict(scene=sid,rows=rows))
    findings.sort(key=lambda x:x['first'])
    result=dict(revision=report['revision'],automatic='PASS' if report['ok'] else 'FAIL',
                visual_judgement='MANUAL',strips=motion['strips'] if motion else [],scenes=scenes,findings=findings)
    report['quality']=dict(file='quality.json',findings=len(findings),visual_judgement='MANUAL')
    save_json(folder/'quality.json',result)
    save_json(folder/'report.json',report)
    return findings

