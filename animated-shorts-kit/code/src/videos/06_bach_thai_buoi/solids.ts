// Solids for 06_bach_thai_buoi using the dedicated 3D Harbor kit
import {harborSolids} from '../../engine/kits/harbor/harbor';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...harborSolids()];
export const LOGIC_SOLIDS: Box[] = [...harborSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
