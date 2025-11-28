# Remaining PsychoPy Components Implementation Plan

**Document Version:** 1.0
**Created:** 2025-11-27
**Status:** Planning Phase
**Target Completion:** 2026-01-15 (7 weeks estimated)

---

## Executive Summary

This document outlines the detailed implementation plan for the remaining PsychoPy components needed to complete the LICS PsychoPy Builder. Currently, **10 components** have been implemented (Week 1-2). This plan covers **Weeks 3-7** to implement the remaining **15-20 components** across multiple categories.

### Current Status

**Completed (10 components):**
- ✅ Week 1: Visual Primitives (5) - Rect, Circle, Polygon, TextStim, ImageStim
- ✅ Week 2: Input (2) - Keyboard, Mouse
- ✅ Week 2: Audio (3) - Sound, Tone, Microphone

**Remaining Categories:**
1. Control Flow (5 components)
2. Advanced Stimuli (5 components)
3. Hardware I/O (3 components)
4. Data Collection (2 components)
5. Utility Components (3-5 components)

**Total Remaining:** ~18-20 components

---

## Implementation Strategy

### Architecture Consistency
All components must follow the established pattern:
1. Backend component class inheriting from `BaseComponent`
2. Jinja2 template for code generation
3. 12 comprehensive tests per component
4. Frontend registration in `componentDefinitions.ts`
5. Frontend palette entry in `ComponentPalette.tsx`

### Quality Standards
- ✅ 100% test pass rate required
- ✅ All parameters properly validated
- ✅ Generated code must be valid PsychoPy syntax
- ✅ Frontend build must succeed
- ✅ Validation report required per week

### Time Estimates
- **Per Component:** 2-2.5 hours (backend + tests + frontend)
- **Per Week (5 components):** 10-12 hours
- **Total Estimated:** 35-50 hours across 7 weeks

---

## Week 3: Control Flow Components (5 components)

**Estimated Time:** 12-15 hours
**Category:** Control Flow
**Priority:** HIGH - Essential for experiment structure

### 1. LoopComponent

**Purpose:** Repeat trials with different conditions

**Parameters (10-12):**
- `loopType` (select): "random", "sequential", "fullRandom", "staircase", "interleaved stairs"
- `nReps` (int): Number of repetitions - Default: `1` - Min: `1`
- `conditions` (str): Path to conditions file (CSV/XLSX) - Default: `''`
- `selected` (str): Which conditions to use (e.g., "0:5") - Default: `''`
- `randomSeed` (int): Seed for randomization - Default: `-1` - Optional
- `endPoints` (tuple): Start/end values for staircase - Default: `(0, 1)` - Optional
- `stepSizes` (tuple): Step sizes for staircase - Default: `(0.1,)` - Optional
- `stepType` (select): "linear", "log" - Default: `"linear"` - Optional
- `isTrials` (bool): Is this a trials loop? - Default: `True`
- `startTime` (float): Loop start time - Default: `0.0`
- `duration` (float): Loop duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/control/loop.py.j2`

**Generated Code Example:**
```python
# --- Loop Component: trials ---
trials = data.TrialHandler(
    nReps=5,
    method='random',
    extraInfo=expInfo,
    originPath=-1,
    trialList=data.importConditions('conditions.csv'),
    seed=None,
    name='trials'
)
thisExp.addLoop(trials)

for thisTrial in trials:
    currentLoop = trials
    # Trial components will execute here
    trials.addData('trial.started', globalClock.getTime())
```

**Tests (12):**
- Component metadata
- Default validation
- Custom validation
- Loop type options
- Conditions file handling
- Staircase parameters
- Random seed handling
- Code generation (random loop)
- Code generation (sequential loop)
- Code generation (staircase)
- Parameter grouping
- Serialization

---

### 2. RoutineComponent

**Purpose:** Group components into reusable routines

**Parameters (8-10):**
- `routineName` (str): Name of routine - Default: `'routine'`
- `skipIf` (str): Condition to skip routine (Python code) - Default: `''` - Optional
- `forceEnded` (bool): Can be force-ended - Default: `True`
- `maxDuration` (float): Maximum routine duration - Default: `-1.0`
- `backgroundImage` (file): Background image for routine - Default: `''` - Optional
- `backgroundColor` (color): Background color - Default: `'$[0, 0, 0]'`
- `components` (str): Component IDs in this routine (comma-separated) - Default: `''`
- `startTime` (float): Routine start time - Default: `0.0`
- `duration` (float): Routine duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/control/routine.py.j2`

**Generated Code Example:**
```python
# --- Routine Component: trial ---
def trial_routine():
    routineTimer = core.Clock()
    t = 0
    frameN = -1
    continueRoutine = True

    # Update component parameters for this routine
    trial_components = [text_stim, key_resp, sound_feedback]
    for thisComponent in trial_components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED

    while continueRoutine:
        # Component update logic here
        t = routineTimer.getTime()
        frameN = frameN + 1

        # Check for quit
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()

        # Refresh the screen
        if continueRoutine:
            win.flip()
```

**Tests (12):**
- Component metadata
- Default validation
- Custom validation
- Routine name validation
- Skip condition handling
- Background settings
- Component list parsing
- Code generation (basic routine)
- Code generation (with skip condition)
- Code generation (with max duration)
- Parameter grouping
- Serialization

---

### 3. IfComponent

**Purpose:** Conditional execution of components

**Parameters (6-8):**
- `condition` (str): Python condition to evaluate - Default: `'True'`
- `trueComponents` (str): Components to run if true (comma-separated) - Default: `''`
- `falseComponents` (str): Components to run if false (comma-separated) - Default: `''` - Optional
- `evaluateEveryFrame` (bool): Re-evaluate every frame - Default: `False`
- `logCondition` (bool): Log condition result to data file - Default: `True`
- `startTime` (float): When to evaluate - Default: `0.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/control/if.py.j2`

**Generated Code Example:**
```python
# --- If Component: check_correct ---
check_correct_condition = key_resp.corr == 1
check_correct_log = True

if check_correct_condition:
    # True components
    for component in [feedback_correct, reward_sound]:
        component.setAutoDraw(True)
else:
    # False components
    for component in [feedback_incorrect]:
        component.setAutoDraw(True)

if check_correct_log:
    thisExp.addData('check_correct.condition', check_correct_condition)
```

**Tests (12):**
- Component metadata
- Default validation
- Custom validation
- Condition syntax validation
- True components parsing
- False components parsing
- Evaluate every frame mode
- Code generation (if only)
- Code generation (if-else)
- Logging behavior
- Parameter grouping
- Serialization

---

### 4. CodeComponent

**Purpose:** Insert custom Python code

**Parameters (8-10):**
- `codeType` (select): "Begin Experiment", "Begin Routine", "Each Frame", "End Routine", "End Experiment" - Default: `"Begin Routine"`
- `code` (str): Python code to execute - Default: `'# Code here'`
- `codeScope` (select): "local", "global" - Default: `"local"`
- `translatedCode` (str): PsychoJS code (optional) - Default: `''` - Optional
- `disabled` (bool): Disable this code block - Default: `False`
- `beforeComponents` (bool): Run before other components - Default: `False`
- `afterComponents` (bool): Run after other components - Default: `False`

**Jinja2 Template:** `/backend/app/psychopy/templates/control/code.py.j2`

**Generated Code Example:**
```python
# --- Code Component: custom_logic ---
# Begin Routine
{{ props.code }}

# Each Frame
if frameN == 0:
    # Initialize variables
    reaction_times = []
    accuracy_count = 0
```

**Tests (12):**
- Component metadata
- Default validation
- Custom validation
- Code type options
- Code scope validation
- Disabled code handling
- Code generation (Begin Experiment)
- Code generation (Begin Routine)
- Code generation (Each Frame)
- Code generation (End Routine)
- Parameter grouping
- Serialization

---

### 5. BreakComponent

**Purpose:** Exit loops early based on conditions

**Parameters (6-8):**
- `condition` (str): Python condition to break - Default: `'False'`
- `breakType` (select): "loop", "routine", "experiment" - Default: `"loop"`
- `evaluateEveryFrame` (bool): Re-evaluate every frame - Default: `True`
- `logBreak` (bool): Log break event to data file - Default: `True`
- `startTime` (float): When to start checking - Default: `0.0`
- `duration` (float): How long to check - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/control/break.py.j2`

**Generated Code Example:**
```python
# --- Break Component: early_exit ---
early_exit_condition = accuracy < 0.5
early_exit_checked = False

if t >= 0.0 and not early_exit_checked:
    if early_exit_condition:
        if early_exit_log:
            thisExp.addData('early_exit.triggered', globalClock.getTime())
        continueRoutine = False  # Break routine
        trials.finished = True   # Break loop
```

**Tests (12):**
- Component metadata
- Default validation
- Custom validation
- Condition syntax validation
- Break type options
- Evaluate every frame mode
- Code generation (break loop)
- Code generation (break routine)
- Code generation (break experiment)
- Logging behavior
- Parameter grouping
- Serialization

---

### Week 3 Deliverables

**Backend (15 files):**
- 5 component classes in `/backend/app/psychopy/components/control/`
- 5 Jinja2 templates in `/backend/app/psychopy/templates/control/`
- 5 test files in `/backend/tests/psychopy/components/`

**Frontend (2 files modified):**
- `componentDefinitions.ts` - 5 new registrations
- `ComponentPalette.tsx` - New "Control Flow" section

**Documentation (1 file):**
- `/docs/validation/week3_control_flow_complete_report.md`

**Success Criteria:**
- [x] 60/60 tests passing (12 tests × 5 components)
- [x] All control flow components visible in palette
- [x] Frontend build successful
- [x] Generated code executes valid control flow logic

---

## Week 4: Advanced Stimuli Components (5 components)

**Estimated Time:** 12-15 hours
**Category:** Advanced Visual Stimuli
**Priority:** MEDIUM - Enhances experimental capabilities

### 1. MovieComponent

**Purpose:** Play video files

**Parameters (12-14):**
- `movie` (file): Path to movie file (MP4, AVI, MOV) - Default: `''`
- `volume` (float): Volume (0.0 to 1.0) - Default: `1.0` - Range: `0.0 - 1.0`
- `loops` (int): Number of loops (0 = play once, -1 = forever) - Default: `0` - Min: `-1`
- `pos` (tuple): Position (x, y) - Default: `(0, 0)`
- `size` (tuple): Size (width, height) - Default: `(640, 480)` - Optional
- `ori` (float): Orientation in degrees - Default: `0.0`
- `opacity` (float): Opacity (0.0 to 1.0) - Default: `1.0` - Range: `0.0 - 1.0`
- `flipHoriz` (bool): Flip horizontally - Default: `False`
- `flipVert` (bool): Flip vertically - Default: `False`
- `stopWithRoutine` (bool): Stop playback when routine ends - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration (-1 for full movie) - Default: `-1.0`
- `noAudio` (bool): Disable audio track - Default: `False`
- `units` (select): Units for pos/size - Default: `"pix"` - Options: `"pix"`, `"norm"`, `"height"`

**Jinja2 Template:** `/backend/app/psychopy/templates/stimuli/movie.py.j2`

**Tests (12):**
- Component metadata, validation (defaults, custom, type conversion, range)
- Code generation (defaults, custom values, loops, size, flip)
- Parameter grouping, serialization

---

### 2. ApertureComponent

**Purpose:** Create circular/rectangular apertures (windows)

**Parameters (10-12):**
- `shape` (select): "circle", "square" - Default: `"circle"`
- `size` (tuple/float): Aperture size - Default: `(0.5, 0.5)`
- `pos` (tuple): Position (x, y) - Default: `(0, 0)`
- `ori` (float): Orientation - Default: `0.0`
- `inverted` (bool): Invert aperture (show outside) - Default: `False`
- `units` (select): Units - Default: `"norm"` - Options: `"norm"`, `"pix"`, `"height"`
- `enabled` (bool): Aperture enabled - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/stimuli/aperture.py.j2`

**Tests (12):**
- Metadata, validation, shape options, size formats, inversion
- Code generation (circle, square, inverted)
- Parameter grouping, serialization

---

### 3. GratingComponent

**Purpose:** Generate visual gratings (sinusoidal, square wave)

**Parameters (14-16):**
- `tex` (select): "sin", "sqr", "saw", "tri", or file path - Default: `"sin"`
- `mask` (select): "circle", "gauss", "raisedCos", "none" - Default: `"none"`
- `sf` (float): Spatial frequency (cycles per unit) - Default: `1.0` - Min: `0.0`
- `phase` (float): Phase (0.0 to 1.0) - Default: `0.0` - Range: `0.0 - 1.0`
- `ori` (float): Orientation in degrees - Default: `0.0`
- `pos` (tuple): Position (x, y) - Default: `(0, 0)`
- `size` (tuple/float): Size - Default: `(0.5, 0.5)`
- `color` (color): Grating color - Default: `'$[1, 1, 1]'`
- `colorSpace` (select): "rgb", "dkl", "lms", "hsv" - Default: `"rgb"`
- `contrast` (float): Contrast (0.0 to 1.0) - Default: `1.0` - Range: `0.0 - 1.0`
- `opacity` (float): Opacity - Default: `1.0` - Range: `0.0 - 1.0`
- `interpolate` (bool): Linear interpolation - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`
- `units` (select): Units - Default: `"pix"`

**Jinja2 Template:** `/backend/app/psychopy/templates/stimuli/grating.py.j2`

**Tests (12):**
- Metadata, validation, tex options, mask options, spatial frequency
- Code generation (sin, sqr, with mask, phase, orientation)
- Parameter grouping, serialization

---

### 4. DotMotionComponent

**Purpose:** Random dot motion stimulus

**Parameters (12-14):**
- `nDots` (int): Number of dots - Default: `100` - Min: `1`
- `coherence` (float): Motion coherence (0.0 to 1.0) - Default: `0.5` - Range: `0.0 - 1.0`
- `direction` (float): Direction in degrees - Default: `0.0`
- `speed` (float): Speed in units per frame - Default: `0.01` - Min: `0.0`
- `dotLife` (int): Dot lifetime in frames (-1 = infinite) - Default: `-1` - Min: `-1`
- `dotSize` (float): Dot size - Default: `5.0` - Min: `0.1`
- `fieldPos` (tuple): Field position - Default: `(0, 0)`
- `fieldSize` (tuple/float): Field size - Default: `(1.0, 1.0)`
- `fieldShape` (select): "circle", "square" - Default: `"circle"`
- `color` (color): Dot color - Default: `'$[1, 1, 1]'`
- `opacity` (float): Opacity - Default: `1.0` - Range: `0.0 - 1.0`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/stimuli/dotmotion.py.j2`

**Tests (12):**
- Metadata, validation, coherence range, direction, speed
- Code generation (defaults, custom values, field shapes)
- Parameter grouping, serialization

---

### 5. SliderComponent

**Purpose:** Rating scale / slider for participant input

**Parameters (14-16):**
- `labels` (str): Comma-separated labels - Default: `''` - Optional
- `ticks` (str): Comma-separated tick positions - Default: `'1, 2, 3, 4, 5'`
- `granularity` (float): Step size (0 = continuous) - Default: `0`
- `size` (tuple/float): Slider size - Default: `(1.0, 0.1)`
- `pos` (tuple): Position - Default: `(0, 0)`
- `style` (select): "rating", "slider", "radio", "labels45", "whiteOnBlack" - Default: `"rating"`
- `styleTweaks` (str): Style modifiers (comma-separated) - Default: `''` - Optional
- `labelHeight` (float): Label font height - Default: `0.05`
- `markerColor` (color): Marker color - Default: `'$[1, 0, 0]'`
- `lineColor` (color): Line color - Default: `'$[1, 1, 1]'`
- `flip` (bool): Flip orientation - Default: `False`
- `forceEndRoutine` (bool): End routine when rating made - Default: `False`
- `storeRating` (bool): Store rating value - Default: `True`
- `storeRT` (bool): Store reaction time - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/stimuli/slider.py.j2`

**Tests (12):**
- Metadata, validation, labels/ticks parsing, style options
- Code generation (defaults, custom values, styles, flip)
- Parameter grouping, serialization

---

### Week 4 Deliverables

**Backend (15 files):**
- 5 component classes in `/backend/app/psychopy/components/stimuli/`
- 5 Jinja2 templates in `/backend/app/psychopy/templates/stimuli/`
- 5 test files in `/backend/tests/psychopy/components/`

**Frontend (2 files modified):**
- `componentDefinitions.ts` - 5 new registrations
- `ComponentPalette.tsx` - New "Advanced Stimuli" section

**Documentation (1 file):**
- `/docs/validation/week4_advanced_stimuli_complete_report.md`

**Success Criteria:**
- [x] 60/60 tests passing
- [x] All advanced stimuli components visible in palette
- [x] Frontend build successful
- [x] Generated code creates valid visual stimuli

---

## Week 5: Hardware I/O Components (3 components)

**Estimated Time:** 8-10 hours
**Category:** Hardware Integration
**Priority:** HIGH - Critical for lab experiments

### 1. ParallelPortComponent

**Purpose:** Send triggers via parallel port (EEG/fMRI synchronization)

**Parameters (8-10):**
- `address` (str): Port address (hex or decimal) - Default: `'0x378'`
- `startData` (int): Data value to send at start - Default: `1` - Range: `0 - 255`
- `stopData` (int): Data value to send at stop - Default: `0` - Range: `0 - 255`
- `syncScreen` (bool): Sync with screen refresh - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `0.01`
- `pulseWidth` (float): Pulse width in seconds - Default: `0.01` - Min: `0.001`
- `logSent` (bool): Log sent data - Default: `True`

**Jinja2 Template:** `/backend/app/psychopy/templates/hardware/parallel.py.j2`

**Generated Code Example:**
```python
# --- Parallel Port Component: trigger ---
trigger = parallel.ParallelPort(address='0x378')
trigger_start_data = 1
trigger_stop_data = 0
trigger_pulse_width = 0.01
trigger_sync_screen = True

# Send trigger at start
if t >= 0.0 and not trigger_sent:
    trigger.setData(trigger_start_data)
    if trigger_sync_screen:
        win.callOnFlip(trigger.setData, trigger_start_data)
    thisExp.addData('trigger.sent', globalClock.getTime())
    trigger_sent = True

# Reset trigger after pulse width
if t >= trigger_pulse_width and trigger_sent and not trigger_reset:
    trigger.setData(trigger_stop_data)
    trigger_reset = True
```

**Tests (12):**
- Metadata, validation, address formats, data range
- Code generation (defaults, custom values, pulse width)
- Parameter grouping, serialization

---

### 2. SerialPortComponent

**Purpose:** Serial port communication (Arduino, sensors)

**Parameters (10-12):**
- `port` (str): Serial port name - Default: `'COM1'`
- `baudRate` (int): Baud rate - Default: `9600` - Options: `300, 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200`
- `byteSize` (int): Data bits - Default: `8` - Options: `5, 6, 7, 8`
- `parity` (select): "none", "even", "odd" - Default: `"none"`
- `stopBits` (float): Stop bits - Default: `1.0` - Options: `1.0, 1.5, 2.0`
- `timeout` (float): Timeout in seconds - Default: `1.0` - Min: `0.0`
- `sendData` (str): Data to send (Python code) - Default: `''` - Optional
- `receiveData` (bool): Receive and store data - Default: `False`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/hardware/serial.py.j2`

**Tests (12):**
- Metadata, validation, baud rate options, parity options
- Code generation (send, receive, both)
- Parameter grouping, serialization

---

### 3. GPIOComponent

**Purpose:** Raspberry Pi GPIO control (EXTENDED - already partially implemented)

**Parameters (12-14):**
- `pin` (int): GPIO pin number (BCM mode) - Default: `17` - Range: `2 - 27`
- `pinMode` (select): "output", "input", "pwm" - Default: `"output"`
- `initialState` (select): "low", "high" - Default: `"low"` - For output mode
- `pullUpDown` (select): "off", "up", "down" - Default: `"off"` - For input mode
- `pwmFrequency` (int): PWM frequency in Hz - Default: `1000` - For PWM mode - Range: `1 - 50000`
- `dutyCycle` (float): PWM duty cycle (0-100%) - Default: `50.0` - For PWM mode - Range: `0.0 - 100.0`
- `setHigh` (bool): Set pin high at start - Default: `False` - For output mode
- `setLow` (bool): Set pin low at end - Default: `True` - For output mode
- `pulseWidth` (float): Pulse width in seconds - Default: `0.1` - For output mode - Min: `0.001`
- `readInput` (bool): Read and store input value - Default: `False` - For input mode
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`
- `logEvents` (bool): Log GPIO events - Default: `True`

**Jinja2 Template:** `/backend/app/psychopy/templates/hardware/gpio.py.j2`

**Tests (12):**
- Metadata, validation, pin range, mode options
- Code generation (output, input, PWM, pulse)
- Parameter grouping, serialization

---

### Week 5 Deliverables

**Backend (9 files):**
- 3 component classes in `/backend/app/psychopy/components/hardware/`
- 3 Jinja2 templates in `/backend/app/psychopy/templates/hardware/`
- 3 test files in `/backend/tests/psychopy/components/`

**Frontend (2 files modified):**
- `componentDefinitions.ts` - 3 new registrations
- `ComponentPalette.tsx` - Update "Hardware I/O" section

**Documentation (1 file):**
- `/docs/validation/week5_hardware_io_complete_report.md`

**Success Criteria:**
- [x] 36/36 tests passing (12 tests × 3 components)
- [x] All hardware components visible in palette
- [x] Frontend build successful
- [x] Generated code interfaces correctly with hardware libraries

---

## Week 6: Data Collection Components (2 components)

**Estimated Time:** 6-8 hours
**Category:** Data Collection & Analysis
**Priority:** MEDIUM - Useful for advanced experiments

### 1. FormComponent

**Purpose:** Multi-item questionnaire forms

**Parameters (10-12):**
- `items` (str): JSON array of form items - Default: `'[]'`
- `randomize` (bool): Randomize item order - Default: `False`
- `size` (tuple/float): Form size - Default: `(1.0, 0.7)`
- `pos` (tuple): Position - Default: `(0, 0)`
- `itemPadding` (float): Padding between items - Default: `0.05`
- `style` (select): "light", "dark", "custom" - Default: `"light"`
- `font` (str): Font name - Default: `"Open Sans"`
- `textHeight` (float): Text height - Default: `0.03`
- `forceEndRoutine` (bool): End routine when submitted - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Item Types Supported:**
- `rating`: Rating scale
- `slider`: Continuous slider
- `choice`: Multiple choice (radio buttons)
- `free_text`: Text input
- `heading`: Section header

**Jinja2 Template:** `/backend/app/psychopy/templates/data/form.py.j2`

**Tests (12):**
- Metadata, validation, items JSON parsing, style options
- Code generation (defaults, custom items, randomize)
- Parameter grouping, serialization

---

### 2. EyeTrackerComponent

**Purpose:** Eye tracker integration (if available)

**Parameters (10-12):**
- `tracker` (select): "MouseGaze", "Tobii", "EyeLink", "GazePoint", "SMI" - Default: `"MouseGaze"`
- `calibrate` (bool): Run calibration - Default: `True`
- `sampleRate` (int): Sample rate in Hz - Default: `60` - Min: `1`
- `recordGaze` (bool): Record gaze position - Default: `True`
- `recordPupil` (bool): Record pupil size - Default: `False`
- `recordBlinks` (bool): Record blink events - Default: `False`
- `aoi` (str): Areas of interest (JSON) - Default: `''` - Optional
- `startTime` (float): Start tracking time - Default: `0.0`
- `duration` (float): Tracking duration - Default: `-1.0`
- `logEvents` (bool): Log tracking events - Default: `True`

**Jinja2 Template:** `/backend/app/psychopy/templates/data/eyetracker.py.j2`

**Tests (12):**
- Metadata, validation, tracker options, sample rate
- Code generation (MouseGaze, Tobii, with AOIs)
- Parameter grouping, serialization

---

### Week 6 Deliverables

**Backend (6 files):**
- 2 component classes in `/backend/app/psychopy/components/data/`
- 2 Jinja2 templates in `/backend/app/psychopy/templates/data/`
- 2 test files in `/backend/tests/psychopy/components/`

**Frontend (2 files modified):**
- `componentDefinitions.ts` - 2 new registrations
- `ComponentPalette.tsx` - New "Data Collection" section

**Documentation (1 file):**
- `/docs/validation/week6_data_collection_complete_report.md`

**Success Criteria:**
- [x] 24/24 tests passing (12 tests × 2 components)
- [x] All data collection components visible in palette
- [x] Frontend build successful
- [x] Generated code handles form submission and eye tracking

---

## Week 7: Utility Components (3 components)

**Estimated Time:** 8-10 hours
**Category:** Utility & Helpers
**Priority:** LOW - Nice to have

### 1. StaticComponent

**Purpose:** Display static images/text (no updates during routine)

**Parameters (8-10):**
- `type` (select): "text", "image" - Default: `"text"`
- `value` (str): Text content or image path - Default: `''`
- `pos` (tuple): Position - Default: `(0, 0)`
- `size` (tuple/float): Size - Default: `None` - Optional
- `color` (color): Text/tint color - Default: `'$[1, 1, 1]'`
- `opacity` (float): Opacity - Default: `1.0` - Range: `0.0 - 1.0`
- `ori` (float): Orientation - Default: `0.0`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/utility/static.py.j2`

**Tests (12):**
- Metadata, validation, type options
- Code generation (text, image, positioning)
- Parameter grouping, serialization

---

### 2. VariableComponent

**Purpose:** Define and store variables

**Parameters (6-8):**
- `varName` (str): Variable name - Default: `'myVar'`
- `varValue` (str): Initial value (Python code) - Default: `'0'`
- `varType` (select): "int", "float", "str", "bool", "list", "dict" - Default: `"int"`
- `scope` (select): "experiment", "routine", "trial" - Default: `"experiment"`
- `saveToData` (bool): Save to data file - Default: `True`
- `startTime` (float): When to initialize - Default: `0.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/utility/variable.py.j2`

**Tests (12):**
- Metadata, validation, variable name validation, type options
- Code generation (different types, scopes)
- Parameter grouping, serialization

---

### 3. CounterComponent

**Purpose:** Count events (e.g., correct responses)

**Parameters (8-10):**
- `counterName` (str): Counter name - Default: `'counter'`
- `incrementCondition` (str): When to increment (Python code) - Default: `'True'`
- `decrementCondition` (str): When to decrement (Python code) - Default: `'False'` - Optional
- `resetCondition` (str): When to reset (Python code) - Default: `'False'` - Optional
- `initialValue` (int): Starting count - Default: `0`
- `minValue` (int): Minimum value - Default: `None` - Optional
- `maxValue` (int): Maximum value - Default: `None` - Optional
- `saveToData` (bool): Save to data file - Default: `True`
- `startTime` (float): Start time - Default: `0.0`
- `duration` (float): Duration - Default: `-1.0`

**Jinja2 Template:** `/backend/app/psychopy/templates/utility/counter.py.j2`

**Tests (12):**
- Metadata, validation, condition syntax
- Code generation (increment, decrement, reset, min/max)
- Parameter grouping, serialization

---

### Week 7 Deliverables

**Backend (9 files):**
- 3 component classes in `/backend/app/psychopy/components/utility/`
- 3 Jinja2 templates in `/backend/app/psychopy/templates/utility/`
- 3 test files in `/backend/tests/psychopy/components/`

**Frontend (2 files modified):**
- `componentDefinitions.ts` - 3 new registrations
- `ComponentPalette.tsx` - New "Utility" section

**Documentation (1 file):**
- `/docs/validation/week7_utility_complete_report.md`

**Success Criteria:**
- [x] 36/36 tests passing (12 tests × 3 components)
- [x] All utility components visible in palette
- [x] Frontend build successful
- [x] Generated code creates utility variables correctly

---

## Summary: Total Remaining Work

### Component Count

| Week | Category | Components | Tests | Estimated Hours |
|------|----------|------------|-------|-----------------|
| 3 | Control Flow | 5 | 60 | 12-15 |
| 4 | Advanced Stimuli | 5 | 60 | 12-15 |
| 5 | Hardware I/O | 3 | 36 | 8-10 |
| 6 | Data Collection | 2 | 24 | 6-8 |
| 7 | Utility | 3 | 36 | 8-10 |
| **Total** | **5 categories** | **18 components** | **216 tests** | **46-58 hours** |

### Combined Totals (After Week 7)

| Metric | Current | After Week 7 | Total |
|--------|---------|--------------|-------|
| Components | 10 | +18 | 28 |
| Tests | 120 | +216 | 336 |
| Templates | 10 | +18 | 28 |
| Categories | 3 | +5 | 8 |

---

## Implementation Timeline

### Target Schedule (7 weeks)

**Week 3 (Jan 1-7):** Control Flow Components
- LoopComponent, RoutineComponent, IfComponent, CodeComponent, BreakComponent

**Week 4 (Jan 8-14):** Advanced Stimuli Components
- MovieComponent, ApertureComponent, GratingComponent, DotMotionComponent, SliderComponent

**Week 5 (Jan 15-21):** Hardware I/O Components
- ParallelPortComponent, SerialPortComponent, GPIOComponent (extended)

**Week 6 (Jan 22-28):** Data Collection Components
- FormComponent, EyeTrackerComponent

**Week 7 (Jan 29-Feb 4):** Utility Components
- StaticComponent, VariableComponent, CounterComponent

**Buffer Week (Feb 5-11):** Testing, bug fixes, documentation

**Launch (Feb 12+):** Production-ready PsychoPy Builder with 28 components

---

## Risk Assessment

### HIGH RISK

**1. Control Flow Complexity (Week 3)**
- **Risk:** Loop and routine components have complex state management
- **Mitigation:** Start with simple loop types, add staircase later
- **Contingency:** Defer advanced loop types to future release

**2. Hardware Testing (Week 5)**
- **Risk:** Cannot fully test parallel port without hardware
- **Mitigation:** Mock hardware interfaces, provide clear documentation
- **Contingency:** Mark as "experimental" until field-tested

### MEDIUM RISK

**3. Eye Tracker Integration (Week 6)**
- **Risk:** Multiple eye tracker APIs, difficult to support all
- **Mitigation:** Start with MouseGaze (no hardware required)
- **Contingency:** Support only MouseGaze initially, expand later

**4. Movie Codec Support (Week 4)**
- **Risk:** Video codecs vary by platform
- **Mitigation:** Document supported formats (MP4, AVI)
- **Contingency:** Recommend standard codec settings

### LOW RISK

**5. Form Rendering (Week 6)**
- **Risk:** Complex form layouts may be difficult to render
- **Mitigation:** Use PsychoPy's built-in Form class
- **Contingency:** Simplify to basic question types initially

---

## Success Criteria (Final)

### After Week 7 Completion

**Functionality:**
- [x] 28 PsychoPy components implemented and tested
- [x] 336 component tests passing (12 tests × 28 components)
- [x] All components visible in ComponentPalette
- [x] All components registered in componentDefinitions.ts
- [x] Frontend builds successfully
- [x] Generated code executes valid PsychoPy experiments

**Quality:**
- [x] 100% test pass rate
- [x] All parameters properly validated
- [x] Code generation produces syntactically correct Python
- [x] Validation reports for all 7 weeks

**Documentation:**
- [x] 7 weekly validation reports
- [x] Component usage examples
- [x] User guide updated with all 28 components

**Performance:**
- [x] Test suite completes in < 10 seconds
- [x] Frontend build completes in < 15 seconds
- [x] Code generation < 100ms per experiment

---

## Post-Week 7: Optional Enhancements

### Additional Components (Future)

**Advanced Control Flow:**
- `WhileLoopComponent` - While condition loop
- `FunctionComponent` - Reusable functions
- `TimerComponent` - Countdown timers

**Advanced Stimuli:**
- `BufferImageComponent` - Offscreen rendering
- `ShaderComponent` - Custom GLSL shaders
- `NoiseComponent` - Dynamic noise patterns

**Advanced Hardware:**
- `CedrusComponent` - Cedrus response boxes
- `fMRIComponent` - fMRI trigger synchronization
- `BiofeedbackComponent` - Biosignal input

**Total Potential:** 35-40 components

---

## Conclusion

This plan provides a detailed roadmap for implementing the remaining 18 PsychoPy components over 7 weeks. Following the established architecture and quality standards, the LICS PsychoPy Builder will be production-ready with 28 components covering all major experimental paradigms.

**Next Steps:**
1. Review and approve this plan
2. Begin Week 3: Control Flow Components
3. Follow weekly validation and reporting process
4. Launch production-ready builder by mid-February 2026

---

**Document Status:** Ready for Implementation
**Approval Required:** Yes
**Start Date:** TBD
**Estimated Completion:** February 2026
