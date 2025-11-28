/**
 * Default properties for different component types.
 * These are used when a new component is added to the canvas.
 */

export const getDefaultProps = (componentType: string): Record<string, any> => {
    const baseProps = {
        startTime: 0.0,
        duration: 1.0,
        depth: 0,
    }

    switch (componentType) {
        // Visual Primitives
        case 'rect':
            return {
                ...baseProps,
                width: 0.5,
                height: 0.5,
                pos: [0, 0],
                ori: 0,
                fillColor: 'white',
                lineColor: 'white',
                lineWidth: 1,
                opacity: 1.0,
                interpolate: true,
            }

        case 'circle':
            return {
                ...baseProps,
                radius: 0.25,
                pos: [0, 0],
                edges: 32,
                fillColor: 'white',
                lineColor: 'white',
                lineWidth: 1,
                opacity: 1.0,
                interpolate: true,
            }

        case 'polygon':
            return {
                ...baseProps,
                edges: 5,
                radius: 0.25,
                pos: [0, 0],
                ori: 0,
                fillColor: 'white',
                lineColor: 'white',
                lineWidth: 1,
                opacity: 1.0,
                interpolate: true,
            }

        case 'textstim':
            return {
                ...baseProps,
                text: 'Hello World',
                font: 'Arial',
                pos: [0, 0],
                height: 0.1,
                color: 'white',
                opacity: 1.0,
                ori: 0,
                wrapWidth: null,
            }

        case 'imagestim':
            return {
                ...baseProps,
                image: '',
                pos: [0, 0],
                size: [0.5, 0.5],
                ori: 0,
                opacity: 1.0,
                interpolate: true,
            }

        // Legacy Stimuli
        case 'text':
            return {
                ...baseProps,
                text: 'Hello World',
                font: 'Arial',
                pos: [0, 0],
                height: 0.1,
                color: 'white',
                opacity: 1.0,
            }

        case 'image':
            return {
                ...baseProps,
                image: '',
                pos: [0, 0],
                size: [0.5, 0.5],
                opacity: 1.0,
            }

        // Input Components
        case 'keyboard':
            return {
                ...baseProps,
                allowedKeys: [],
                storeKeys: 'last key',
                forceEndRoutine: true,
            }

        case 'mouse':
            return {
                ...baseProps,
                saveMouseState: 'on click',
                forceEndRoutine: false,
                newClicksOnly: true,
                validButtons: [0, 1, 2],
                store: 'last button',
                timeRelativeTo: 'mouse onset',
                clickWhenDown: false,
                savePosition: true,
                saveClicks: true,
            }

        // Audio Components
        case 'sound':
            return {
                ...baseProps,
                sound: '',
                volume: 1.0,
                loops: 0,
                stereo: true,
                hamming: true,
                sampleRate: 44100,
                blockSize: 128,
                stopWithRoutine: true,
                syncScreenRefresh: false,
                preLoad: false,
            }

        case 'tone':
            return {
                ...baseProps,
                frequency: 440,
                volume: 1.0,
                duration: 1.0,
                sampleRate: 44100,
            }

        case 'microphone':
            return {
                ...baseProps,
                device: null,
                sampleRate: 48000,
                channels: 2,
                maxRecordingSize: 24000,
                stopWithRoutine: true,
                transcribe: false,
            }

        // Control Flow Components
        case 'loop':
            return {
                ...baseProps,
                loopType: 'random',
                nReps: 5,
                conditions: [],
            }

        case 'routine':
            return {
                ...baseProps,
                name: 'routine',
            }

        case 'if':
            return {
                ...baseProps,
                condition: 'True',
            }

        case 'code':
            return {
                ...baseProps,
                beforeExperiment: '',
                beginExperiment: '',
                beginRoutine: '',
                eachFrame: '',
                endRoutine: '',
                endExperiment: '',
            }

        case 'break':
            return {
                ...baseProps,
            }

        // I/O Components
        case 'gpio':
            return {
                ...baseProps,
                pin: 17,
                state: 'HIGH',
            }

        // Deprecated Touch Tasks
        case 'start_screen':
            return {
                ...baseProps,
                text: 'Touch to Start',
                backgroundColor: '#1a1a1a',
                textColor: '#ffffff',
            }

        case 'touch_target':
            return {
                ...baseProps,
                x: 0,
                y: 0,
                size: 100,
                color: '#3b82f6',
                shape: 'circle',
            }

        case 'touch_task_controller':
            return {
                ...baseProps,
                numTrials: 10,
                successThreshold: 100,
                failureThreshold: 200,
            }

        default:
            return baseProps
    }
}
