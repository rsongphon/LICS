export interface Param {
    val: any;
    valType: string;
    updates?: string | null;
}

export interface ComponentJSON {
    type: string;
    name: string;
    params: Record<string, Param>;
}

export interface RoutineJSON {
    name: string;
    components: ComponentJSON[];
}

export interface FlowEntryJSON {
    type: 'Routine' | 'LoopInitiator' | 'LoopTerminator';
    name: string;
    id: string;
    loopType?: string; // Only for LoopInitiator
}

export interface ExperimentMetadata {
    name: string;
    version: string;
}

export interface ExperimentJSON {
    metadata: ExperimentMetadata;
    flow: FlowEntryJSON[];
    routines: Record<string, RoutineJSON>;
}
