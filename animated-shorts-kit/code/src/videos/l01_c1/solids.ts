import {livingRoomSolids} from '../../engine/kits/livingroom/livingroom';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...livingRoomSolids()];
export const LOGIC_SOLIDS: Box[] = [...livingRoomSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
