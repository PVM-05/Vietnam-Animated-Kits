"""Unit tests for PVM Vietnamese semantic caption chunking (| delimiters, [[ ]], {{ }}, << >>, number+unit, proper names, compounds)."""
import sys
sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\tools")
from pvm_voice import expand_pipe_caption, smart_caption_chunks, _cannot_split_between


def test_pipe_delimiters():
    s = "Khi [[Bạch Thái Bưởi]] | thuê <<3 con tàu>> cũ | chạy tuyến {{Nam Định}}"
    tokens, sizes = expand_pipe_caption(s)
    caps = smart_caption_chunks([[t, 0, 0.2] for t in tokens], sizes)
    rendered = [" ".join(tokens[a:b + 1]) for a, b in caps]
    assert rendered == [
        "Khi [[Bạch]] [[Thái]] [[Bưởi]]",
        "thuê <<3>> <<con>> <<tàu>> cũ",
        "chạy tuyến {{Nam}} {{Định}}",
    ], f"Unexpected pipe chunks: {rendered}"


def test_auto_protects_entities_numbers_compounds():
    s = "Nếu toàn bộ {{Việt Nam}} bị mất điện suốt <<30 ngày>> cùng [[Bạch Thái Bưởi]]"
    tokens, _ = expand_pipe_caption(s)
    words = [[t, i * 0.2, (i + 1) * 0.2] for i, t in enumerate(tokens)]
    caps = smart_caption_chunks(words)
    # Verify NO boundary between chunks violates semantic rules
    for ci in range(len(caps) - 1):
        w_l = words[caps[ci][1]][0]
        w_r = words[caps[ci + 1][0]][0]
        assert not _cannot_split_between(w_l, w_r), f"Broken split: {w_l} | {w_r}"


def test_detects_bad_splits():
    assert _cannot_split_between("30", "ngày")
    assert _cannot_split_between("mất", "điện")
    assert _cannot_split_between("[[Bạch]]", "[[Thái]]")
    assert _cannot_split_between("Nam", "Định")
    assert not _cannot_split_between("rồi.", "Họ")


if __name__ == "__main__":
    test_pipe_delimiters()
    test_auto_protects_entities_numbers_compounds()
    test_detects_bad_splits()
    print("CAPTION_TESTS_PASS: all 3 suites passed!")
