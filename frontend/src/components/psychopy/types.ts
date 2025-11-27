
export interface BaseComponentParams {
    name: string;
    startType: 'time (s)' | 'frame N' | 'condition';
    startVal: string | number;
    stopType: 'duration (s)' | 'duration (frames)' | 'time (s)' | 'frame N' | 'condition';
    stopVal: string | number;
    startEstim: string | number;
    durationEstim: string | number;
    saveStartStop: boolean;
    syncScreenRefresh: boolean;
    disabled: boolean;
}

export interface BaseVisualComponentParams extends BaseComponentParams {
    units: 'from exp settings' | 'deg' | 'cm' | 'pix' | 'norm' | 'height' | 'degFlatPos' | 'degFlat';
    color: string;
    colorSpace: 'named' | 'hex' | 'rgb' | 'dkl' | 'lms' | 'hsv';
    pos: [number, number];
    ori: number;
    opacity: number | undefined;
    contrast: number;
    validator?: string;
}

export interface TextComponentParams extends BaseVisualComponentParams {
    text: string;
    font: string;
    letterHeight: number;
    wrapWidth: number | undefined;
    flip: 'horiz' | 'vert' | 'None';
    languageStyle: 'LTR' | 'RTL' | 'Arabic';
    draggable: boolean;
}

export interface ImageComponentParams extends BaseVisualComponentParams {
    image: string;
    mask: string | undefined;
    textureResolution: 32 | 64 | 128 | 256 | 512;
    interpolate: 'linear' | 'nearest';
    flipVert: boolean;
    flipHoriz: boolean;
    anchor: 'center' | 'top-center' | 'bottom-center' | 'center-left' | 'center-right' | 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right';
}

export interface KeyboardComponentParams extends BaseComponentParams {
    allowedKeys: string[]; // or string comma separated? usually list in psychopy
    registerOn: 'press' | 'release';
    forceEndRoutine: boolean;
    discardPrevious: boolean;
    store: 'last key' | 'first key' | 'all keys' | 'nothing';
    storeCorrect: boolean;
    correctAns: string;
}

export interface SoundComponentParams extends BaseComponentParams {
    sound: string;
    volume: number;
    hamming: boolean;
    stopWithRoutine: boolean;
    forceEndRoutine: boolean;
}

export interface MouseComponentParams extends BaseComponentParams {
    saveMouseState: 'final' | 'on click' | 'on valid click' | 'every frame' | 'never';
    forceEndRoutineOnPress: 'never' | 'any click' | 'valid click' | 'correct click';
    timeRelativeTo: 'mouse onset' | 'experiment' | 'routine';
    newClicksOnly: boolean;
    clickable: string[];
    saveParamsClickable: string[];
    storeCorrect: boolean;
    correctAns: string;
}

export type ComponentParams =
    | TextComponentParams
    | ImageComponentParams
    | KeyboardComponentParams
    | SoundComponentParams
    | MouseComponentParams;
