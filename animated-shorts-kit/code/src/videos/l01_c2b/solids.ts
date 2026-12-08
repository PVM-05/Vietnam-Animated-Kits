import {classroomSolids} from '../../engine/kits/classroom/classroom';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...classroomSolids()];
export const LOGIC_SOLIDS: Box[] = [...classroomSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
