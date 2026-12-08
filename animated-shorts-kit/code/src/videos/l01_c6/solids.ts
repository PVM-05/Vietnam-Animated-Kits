import {mysteryVillageSolids} from '../../engine/kits/mystery_village/mystery_village';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...mysteryVillageSolids()];
export const LOGIC_SOLIDS: Box[] = [...mysteryVillageSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
