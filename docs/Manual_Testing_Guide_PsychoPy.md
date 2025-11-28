# Manual Testing Guide - PsychoPy/PsychoJS Integration

## Overview

This guide provides step-by-step instructions for manually testing all PsychoPy and PsychoJS functionality in the LICS platform.

**Testing Scope:**
- Experiment builder interface
- Component palette and properties
- Python code generation
- JavaScript/HTML code generation
- Browser-based preview
- Export functionality
- All 15 implemented components

**Estimated Testing Time:** 2-3 hours for complete coverage

**Prerequisites:**
- LICS platform running (`docker-compose up`)
- User account created
- Modern web browser (Chrome, Firefox, or Safari)

---

## Test Environment Setup

### 1. Start LICS Platform

```bash
cd /Users/beacon/LICS
docker-compose up
```

**Verify Services Running:**
- ✅ Backend: http://localhost:8000/docs
- ✅ Frontend: http://localhost:5173
- ✅ Database: Port 5432
- ✅ MQTT: Port 1883

### 2. Login to LICS

1. Navigate to http://localhost:5173
2. Login with credentials:
   - Email: `admin@lics.com`
   - Password: (your admin password)
3. Verify successful login to dashboard

### 3. Create Test Experiment

1. Click "Experiments" in navigation
2. Click "Create Experiment"
3. Fill in details:
   - Name: `Manual Test Experiment`
   - Description: `Testing PsychoPy/PsychoJS integration`
4. Click "Create"
5. Click "Edit" to open builder

**Expected Result:** Builder opens with empty canvas

---

## Section 1: Builder Interface Tests

### Test 1.1: Component Palette Visibility

**Objective:** Verify all component categories are visible

**Steps:**
1. Locate Component Palette on left side of builder
2. Verify sections exist:
   - ✅ Visual Components (5 items)
   - ✅ Input Components (2 items)
   - ✅ Audio Components (3 items)
   - ✅ Control Flow (5 items)
   - ✅ Touch Tasks (3 items - if applicable)

**Expected Result:**
- All sections visible
- Each section shows component count
- Icons displayed correctly

**Pass/Fail:** ___________

---

### Test 1.2: Drag and Drop Component

**Objective:** Test drag-and-drop functionality

**Steps:**
1. Click and hold "Text" component from Visual Components
2. Drag onto canvas
3. Release mouse button
4. Observe node appears on canvas

**Expected Result:**
- Component node appears where dropped
- Node shows component name
- Node has visual indicators (border, label)

**Pass/Fail:** ___________

---

### Test 1.3: Component Selection

**Objective:** Test component selection and properties panel

**Steps:**
1. Click on the text node you created
2. Observe Properties Panel on right side
3. Verify properties panel shows:
   - Component type header
   - Property fields (text, font, position, etc.)
   - Save button

**Expected Result:**
- Properties panel updates when component selected
- All fields visible and editable
- Default values populated

**Pass/Fail:** ___________

---

### Test 1.4: Edit Component Properties

**Objective:** Test property editing

**Steps:**
1. With text component selected, edit properties:
   - Text: `"Hello World"`
   - Font: `Arial`
   - Font Size: `0.1`
   - Position X: `0`
   - Position Y: `0`
   - Color: `white`
2. Observe changes save automatically

**Expected Result:**
- Changes persist when clicking outside fields
- No errors in browser console
- Component properties update in real-time

**Pass/Fail:** ___________

---

### Test 1.5: Delete Component

**Objective:** Test component deletion

**Steps:**
1. Select text component
2. Press Delete key (or Backspace)
3. Observe component removed from canvas

**Expected Result:**
- Component disappears
- Properties panel clears
- No errors

**Pass/Fail:** ___________

---

### Test 1.6: Save Experiment

**Objective:** Test experiment saving

**Steps:**
1. Add a text component with custom properties
2. Click "Save" button in top toolbar
3. Observe success notification

**Expected Result:**
- Green toast notification: "Experiment saved."
- No errors
- Saved indicator updates

**Pass/Fail:** ___________

---

## Section 2: Python Compilation Tests

### Test 2.1: Compile Simple Experiment (Python)

**Objective:** Test Python code generation for basic experiment

**Steps:**
1. Create new test or clear existing experiment
2. Add components:
   - TextStim (text: "Press any key", pos: [0, 0])
   - Keyboard (allowedKeys: "space")
3. Click "Save"
4. Click "Compile Python" button
5. Wait for compilation
6. Switch to "Python Code" tab

**Expected Result:**
- Compilation succeeds (green toast: "Python code generated.")
- Python Code tab shows generated code
- Code includes:
  - `from psychopy import visual, core, event`
  - Window initialization
  - TextStim creation
  - Keyboard creation
  - Event loop
  - `core.quit()`

**Pass/Fail:** ___________

**Code Quality Checks:**
- [ ] Valid Python syntax (no red underlines in Monaco)
- [ ] Proper indentation
- [ ] All components included
- [ ] Component names match designer

---

### Test 2.2: Compile Complex Experiment (Python)

**Objective:** Test Python compilation with multiple component types

**Steps:**
1. Create experiment with:
   - TextStim (instructions)
   - ImageStim (image path: "stimulus.png")
   - Rect (size: [0.2, 0.2], fillColor: "red")
   - Keyboard (allowedKeys: "left,right")
   - Sound (sound file: "beep.wav")
2. Save and compile to Python
3. Review generated code

**Expected Result:**
- All components appear in correct order
- Each component has init, update, and cleanup code
- Import statements include all needed modules
- No syntax errors

**Pass/Fail:** ___________

---

### Test 2.3: Python Compilation Error Handling

**Objective:** Test error handling for invalid configurations

**Steps:**
1. Create experiment with intentionally invalid data:
   - TextStim with empty required field (if validation exists)
2. Attempt to compile

**Expected Result:**
- Compilation fails gracefully
- Error message displayed to user
- No application crash

**Pass/Fail:** ___________

---

## Section 3: JavaScript Compilation Tests

### Test 3.1: Compile Simple Experiment (JavaScript)

**Objective:** Test JavaScript/HTML code generation

**Steps:**
1. Create simple experiment:
   - TextStim (text: "Welcome!", pos: [0, 0])
   - Keyboard (allowedKeys: "space")
2. Save experiment
3. Click "Compile JavaScript" button
4. Wait for compilation
5. Switch to "JavaScript Preview" tab

**Expected Result:**
- Green toast: "JavaScript code generated."
- JavaScript Preview tab shows preview interface
- "Run Preview" button enabled
- "Show HTML Source" button visible
- "Export ZIP" button enabled

**Pass/Fail:** ___________

---

### Test 3.2: View HTML Source

**Objective:** Verify generated HTML structure

**Steps:**
1. In JavaScript Preview tab, click "Show HTML Source"
2. Review HTML content

**Expected Result:**
- HTML document structure visible
- Contains `<!DOCTYPE html>`
- Includes PsychoJS library reference
- Contains experiment initialization code
- JavaScript code embedded in `<script>` tags

**Code Quality Checks:**
- [ ] Valid HTML5 structure
- [ ] PsychoJS CDN link present (2023.2.3)
- [ ] Experiment title matches experiment name
- [ ] JavaScript code includes component initialization

**Pass/Fail:** ___________

---

### Test 3.3: Run Preview in Browser

**Objective:** Test iframe-based experiment execution

**Steps:**
1. In JavaScript Preview tab, ensure "Show HTML Source" is OFF
2. Click "Run Preview" button
3. Observe iframe content
4. Interact with experiment:
   - Read text displayed
   - Press space key (or configured key)
5. Observe experiment behavior

**Expected Result:**
- Iframe loads experiment
- Text component displays correctly
- Participant info dialog may appear (can be skipped for testing)
- Keyboard input detected
- Experiment runs without errors
- Browser console shows no errors (F12 → Console tab)

**Visual Checks:**
- [ ] Background color correct
- [ ] Text readable
- [ ] Font size appropriate
- [ ] Text color matches settings
- [ ] No visual artifacts

**Pass/Fail:** ___________

---

### Test 3.4: Stop Preview

**Objective:** Test stopping running experiment

**Steps:**
1. With experiment running in preview
2. Click "Stop" button (button changes from "Run Preview" to "Stop")
3. Observe experiment stops

**Expected Result:**
- Iframe content clears or shows "Preview stopped" message
- Button changes back to "Run Preview"
- Can start preview again

**Pass/Fail:** ___________

---

### Test 3.5: Compile All Component Types (JavaScript)

**Objective:** Verify all 15 components compile to JavaScript correctly

**Test Matrix:**

| Component | Added | Compiled | Preview Works | Pass/Fail |
|-----------|-------|----------|---------------|-----------|
| **Visual Components** |
| TextStim | ☐ | ☐ | ☐ | _______ |
| Rect | ☐ | ☐ | ☐ | _______ |
| Circle | ☐ | ☐ | ☐ | _______ |
| Polygon | ☐ | ☐ | ☐ | _______ |
| ImageStim | ☐ | ☐ | ☐ | _______ |
| **Input Components** |
| Keyboard | ☐ | ☐ | ☐ | _______ |
| Mouse | ☐ | ☐ | ☐ | _______ |
| **Audio Components** |
| Sound | ☐ | ☐ | ☐ | _______ |
| Tone | ☐ | ☐ | ☐ | _______ |
| Microphone* | ☐ | ☐ | ☐ | _______ |
| **Control Flow** |
| Code | ☐ | ☐ | ☐ | _______ |
| Break | ☐ | ☐ | ☐ | _______ |
| If | ☐ | ☐ | ☐ | _______ |
| Loop | ☐ | ☐ | ☐ | _______ |
| Routine | ☐ | ☐ | ☐ | _______ |

*Microphone requires HTTPS or localhost and user permission

**Steps for each component:**
1. Create experiment with single component
2. Configure realistic properties
3. Compile to JavaScript
4. Run preview
5. Verify component appears/functions

**Overall Pass/Fail:** ___________

---

## Section 4: Export Functionality Tests

### Test 4.1: Export JavaScript Package

**Objective:** Test ZIP export for JavaScript experiments

**Steps:**
1. Create and compile experiment to JavaScript
2. Go to JavaScript Preview tab
3. Click "Export ZIP" button
4. Observe browser download
5. Check Downloads folder for ZIP file

**Expected Result:**
- ZIP file downloads automatically
- Filename format: `{ExperimentName}_javascript.zip`
- File size: 5-50 KB (depending on complexity)
- No errors

**Pass/Fail:** ___________

---

### Test 4.2: Verify ZIP Contents (JavaScript)

**Objective:** Validate exported ZIP package structure

**Steps:**
1. Extract downloaded ZIP file
2. Verify contents:
   - [ ] `{ExperimentName}.html` file present
   - [ ] `README.md` file present
   - [ ] `resources/` directory present
   - [ ] `resources/.gitkeep` file present

**Expected Result:**
- All expected files/directories present
- File sizes reasonable (HTML: 1-20 KB, README: 1-5 KB)

**Pass/Fail:** ___________

---

### Test 4.3: Verify README Content

**Objective:** Check README completeness

**Steps:**
1. Open `README.md` in text editor
2. Verify sections exist:
   - [ ] Experiment title (matches name)
   - [ ] Description section
   - [ ] Running instructions (Option 1: Direct browser)
   - [ ] Running instructions (Option 2: Local server)
   - [ ] Browser requirements
   - [ ] PsychoJS version information
   - [ ] Data collection notes
   - [ ] Troubleshooting section
   - [ ] Support links
   - [ ] Generated by LICS footer
   - [ ] Experiment ID
   - [ ] Export timestamp

**Expected Result:**
- All sections present
- Markdown formatted correctly
- Information accurate
- No placeholder text like "TODO"

**Pass/Fail:** ___________

---

### Test 4.4: Run Exported Experiment Standalone

**Objective:** Verify exported experiment runs independently

**Steps:**
1. From extracted ZIP, double-click `{ExperimentName}.html`
2. Observe experiment opens in default browser
3. Test experiment functionality:
   - Visual components render
   - Input works (keyboard/mouse)
   - Experiment progresses
4. Check browser console (F12) for errors

**Expected Result:**
- Experiment runs without LICS platform
- All components function correctly
- No console errors (warnings OK)
- Data logged to console

**Visual Verification:**
- [ ] Background renders correctly
- [ ] Text components visible
- [ ] Images load (if using absolute URLs)
- [ ] Sounds play (if included)
- [ ] Layout matches builder design

**Pass/Fail:** ___________

---

### Test 4.5: Export Python Package

**Objective:** Test ZIP export for Python experiments

**Steps:**
1. Compile experiment to Python
2. Use API to export Python package:
   ```bash
   curl -X GET "http://localhost:8000/api/v1/experiments/{id}/export?target=python" \
     -H "Authorization: Bearer {token}" \
     -o experiment_python.zip
   ```
   (Replace `{id}` and `{token}` with actual values)
3. Extract ZIP file
4. Verify contents:
   - [ ] `{ExperimentName}.py` file
   - [ ] `requirements.txt` file
   - [ ] `README.md` file
   - [ ] `data/` directory
   - [ ] `data/.gitkeep` file

**Expected Result:**
- ZIP downloads successfully
- All files present
- Python script is valid syntax

**Pass/Fail:** ___________

---

### Test 4.6: Verify Python Script Validity

**Objective:** Check exported Python code is valid

**Steps:**
1. Open `{ExperimentName}.py` in text editor or IDE
2. Run Python syntax check:
   ```bash
   python -m py_compile {ExperimentName}.py
   ```
3. Verify no syntax errors

**Expected Result:**
- No syntax errors
- Import statements present
- PsychoPy code structure correct
- Comments included

**Pass/Fail:** ___________

---

## Section 5: Component-Specific Tests

### Test 5.1: Visual Components - TextStim

**Objective:** Test all TextStim properties

**Test Configuration:**
- Text: `"Testing 123"`
- Font: `Arial`
- Font Size: `0.15`
- Position: `[0.2, 0.3]`
- Color: `red`
- Opacity: `0.8`

**Steps:**
1. Add TextStim with above properties
2. Compile to JavaScript
3. Run preview
4. Verify visual appearance matches settings

**Expected Result:**
- Text displays "Testing 123"
- Font is Arial
- Size is larger (0.15 height units)
- Position offset to right and up
- Text is red
- Slightly transparent (80% opacity)

**Pass/Fail:** ___________

---

### Test 5.2: Visual Components - Rect

**Objective:** Test rectangle rendering

**Test Configuration:**
- Width: `0.3`
- Height: `0.2`
- Position: `[0, 0]`
- Fill Color: `blue`
- Line Color: `yellow`
- Line Width: `5`

**Steps:**
1. Add Rect with above properties
2. Compile to JavaScript
3. Run preview

**Expected Result:**
- Blue filled rectangle visible
- Yellow border/outline
- Border width noticeable
- Centered on screen

**Pass/Fail:** ___________

---

### Test 5.3: Visual Components - Circle

**Objective:** Test circle rendering

**Test Configuration:**
- Radius: `0.15`
- Position: `[0, 0]`
- Fill Color: `green`
- Edges: `128` (default - creates smooth circle)

**Steps:**
1. Add Circle with properties
2. Compile and preview

**Expected Result:**
- Smooth green circle
- Centered on screen
- No jagged edges

**Pass/Fail:** ___________

---

### Test 5.4: Visual Components - Polygon

**Objective:** Test custom polygon shapes

**Test Configuration:**
- Edges: `6` (hexagon)
- Radius: `0.2`
- Fill Color: `purple`

**Steps:**
1. Add Polygon
2. Set properties
3. Compile and preview

**Expected Result:**
- Hexagon shape visible
- Purple fill
- Regular shape (equal sides)

**Pass/Fail:** ___________

---

### Test 5.5: Visual Components - ImageStim

**Objective:** Test image display

**Test Configuration:**
- Image: Use publicly accessible URL (e.g., `https://picsum.photos/200`)
- Position: `[0, 0]`
- Size: `[0.5, 0.5]`

**Steps:**
1. Add ImageStim with URL
2. Compile to JavaScript
3. Run preview

**Expected Result:**
- Image loads and displays
- Correct size
- Centered on screen
- No broken image icon

**Note:** If image fails to load, check:
- URL is accessible
- CORS headers allow loading
- Internet connection active

**Pass/Fail:** ___________

---

### Test 5.6: Input Components - Keyboard

**Objective:** Test keyboard response collection

**Test Configuration:**
- Allowed Keys: `left,right,space`
- Store: `last key`
- Force End Routine: `true`
- Correct Answer: `space` (optional)

**Steps:**
1. Create experiment with:
   - TextStim: "Press LEFT, RIGHT, or SPACE"
   - Keyboard component with above settings
2. Compile to JavaScript
3. Run preview
4. Press different keys:
   - Press 'a' (not allowed)
   - Press 'left' (allowed)
   - Press 'right' (allowed)
   - Press 'space' (allowed)
5. Open browser console (F12)
6. Check for keyboard event logging

**Expected Result:**
- Only allowed keys register
- Last key press stored
- Routine ends after keypress
- Console logs key presses

**Pass/Fail:** ___________

---

### Test 5.7: Input Components - Mouse

**Objective:** Test mouse click detection

**Test Configuration:**
- Clickable Objects: (none for basic test)
- Store Mouse State: `true`
- Force End Routine: `true`

**Steps:**
1. Create experiment with:
   - TextStim: "Click anywhere"
   - Mouse component
2. Compile and preview
3. Click in preview window
4. Check console for mouse events

**Expected Result:**
- Mouse clicks detected
- Position logged to console
- Routine ends after click

**Pass/Fail:** ___________

---

### Test 5.8: Audio Components - Sound

**Objective:** Test audio playback

**Test Configuration:**
- Sound File: Use test tone or URL
- Volume: `0.5`
- Loops: `0` (play once)

**Steps:**
1. Add Sound component
2. Configure with audio file URL
3. Compile to JavaScript
4. Run preview
5. Listen for audio playback

**Expected Result:**
- Sound plays when component starts
- Volume audible but not too loud
- Plays once (no looping)

**Note:** Ensure browser volume is on

**Pass/Fail:** ___________

---

### Test 5.9: Audio Components - Tone

**Objective:** Test pure tone generation

**Test Configuration:**
- Frequency: `440` (A4 note)
- Volume: `0.3`
- Duration: `1.0` seconds
- Waveform: `sine`

**Steps:**
1. Add Tone component
2. Set properties
3. Compile and preview
4. Listen for tone

**Expected Result:**
- Clear 440 Hz tone plays
- Lasts approximately 1 second
- Smooth sine wave (no harsh sound)

**Pass/Fail:** ___________

---

### Test 5.10: Audio Components - Microphone

**Objective:** Test browser recording (requires permission)

**Test Configuration:**
- Record for: `3.0` seconds
- Transcribe: `false` (optional)
- Device: `default`

**Steps:**
1. Add Microphone component
2. Compile to JavaScript
3. Run preview
4. When prompted, allow microphone access
5. Speak into microphone during recording
6. Check console for recording completion

**Expected Result:**
- Browser requests microphone permission
- Recording starts after permission granted
- Recording stops after duration
- Console logs recording event

**Important:**
- Only works on HTTPS or localhost
- Requires user permission
- May not work in some browsers

**Pass/Fail:** ___________

---

### Test 5.11: Control Flow - Code Component

**Objective:** Test custom JavaScript injection

**Test Configuration:**
- Code Type: `Begin Experiment`
- Code:
  ```javascript
  console.log('Experiment started!');
  var trialCount = 0;
  ```

**Steps:**
1. Add Code component
2. Set code type and code
3. Add another Code component:
   - Code Type: `Each Frame`
   - Code: `trialCount++; console.log('Frame:', trialCount);`
4. Compile to JavaScript
5. Run preview
6. Check browser console

**Expected Result:**
- "Experiment started!" logged once
- Frame counter increments each frame
- No JavaScript errors

**Pass/Fail:** ___________

---

### Test 5.12: Control Flow - Loop Component

**Objective:** Test trial loops

**Test Configuration:**
- Loop Type: `random`
- Repetitions: `3`
- (No conditions file for basic test)

**Steps:**
1. Add Loop component
2. Configure settings
3. Add TextStim inside loop scope
4. Compile to JavaScript
5. Run preview
6. Observe loop iterations in console

**Expected Result:**
- Trial repeats 3 times
- Random order (if applicable)
- Console shows iteration count

**Pass/Fail:** ___________

---

### Test 5.13: Control Flow - If Component

**Objective:** Test conditional component execution

**Test Configuration:**
- Condition: `Math.random() > 0.5`
- True Components: `text_true`
- False Components: `text_false`

**Steps:**
1. Add If component
2. Set condition
3. Add two TextStims:
   - ID: `text_true`, Text: "TRUE BRANCH"
   - ID: `text_false`, Text: "FALSE BRANCH"
4. Link to If component
5. Compile and preview multiple times
6. Observe which text displays

**Expected Result:**
- Sometimes shows "TRUE BRANCH"
- Sometimes shows "FALSE BRANCH"
- Never shows both
- Approximately 50/50 distribution over multiple runs

**Pass/Fail:** ___________

---

### Test 5.14: Control Flow - Break Component

**Objective:** Test early loop termination

**Test Configuration:**
- Condition: `trialCount > 2`
- Break Type: `loop`

**Steps:**
1. Create loop with 10 repetitions
2. Add Break component with condition
3. Add code to increment trialCount
4. Compile and preview
5. Check console logs

**Expected Result:**
- Loop terminates after 3 trials
- Not all 10 trials execute
- Console shows break event

**Pass/Fail:** ___________

---

### Test 5.15: Control Flow - Routine Component

**Objective:** Test routine grouping and skip conditions

**Test Configuration:**
- Skip Condition: `false` (always run)
- Max Duration: `5.0` seconds
- Components: List component IDs

**Steps:**
1. Add Routine component
2. Configure settings
3. Add multiple components to routine
4. Compile and preview

**Expected Result:**
- Routine executes
- All components within routine display
- Routine respects max duration

**Pass/Fail:** ___________

---

## Section 6: Error Handling Tests

### Test 6.1: Compile Without Components

**Objective:** Test compilation of empty experiment

**Steps:**
1. Create new experiment
2. Don't add any components
3. Click "Compile JavaScript"

**Expected Result:**
- Compilation succeeds
- Minimal valid code generated
- No errors
- Preview shows empty experiment

**Pass/Fail:** ___________

---

### Test 6.2: Export Before Compilation

**Objective:** Test export without compiled code

**Steps:**
1. Create experiment
2. Add components but DON'T compile
3. Try to click "Export ZIP" button

**Expected Result:**
- Button is disabled OR
- Error message: "Experiment not compiled. Compile first."
- No ZIP download
- Clear user feedback

**Pass/Fail:** ___________

---

### Test 6.3: Invalid Component Configuration

**Objective:** Test validation of component properties

**Steps:**
1. Add TextStim
2. Set invalid values:
   - Font Size: `-1` (negative)
   - Position X: `"invalid"` (string instead of number)
3. Try to compile

**Expected Result:**
- Validation errors shown (ideally)
- OR compilation fails gracefully
- Error message indicates issue
- No application crash

**Pass/Fail:** ___________

---

### Test 6.4: Network Error During Compilation

**Objective:** Test offline/network failure handling

**Steps:**
1. Open browser DevTools (F12)
2. Go to Network tab
3. Set throttling to "Offline"
4. Try to compile experiment
5. Observe error handling

**Expected Result:**
- Error message displayed
- User informed of network issue
- No application hang
- Can retry after network restored

**Pass/Fail:** ___________

---

## Section 7: Cross-Browser Testing

### Test 7.1: Chrome/Edge Testing

**Browser:** Chrome or Edge (version 90+)

**Steps:**
1. Open LICS in Chrome/Edge
2. Complete Tests 3.1-3.4 (JavaScript compilation and preview)
3. Complete Test 4.1 (Export)
4. Run exported experiment in Chrome/Edge

**Results:**
- Compilation: Pass/Fail ___________
- Preview: Pass/Fail ___________
- Export: Pass/Fail ___________
- Standalone: Pass/Fail ___________

**Notes:** _________________________________

---

### Test 7.2: Firefox Testing

**Browser:** Firefox (version 88+)

**Steps:**
1. Open LICS in Firefox
2. Complete Tests 3.1-3.4
3. Complete Test 4.1
4. Run exported experiment in Firefox

**Results:**
- Compilation: Pass/Fail ___________
- Preview: Pass/Fail ___________
- Export: Pass/Fail ___________
- Standalone: Pass/Fail ___________

**Notes:** _________________________________

---

### Test 7.3: Safari Testing

**Browser:** Safari (version 14+)

**Steps:**
1. Open LICS in Safari
2. Complete Tests 3.1-3.4
3. Complete Test 4.1
4. Run exported experiment in Safari

**Results:**
- Compilation: Pass/Fail ___________
- Preview: Pass/Fail ___________
- Export: Pass/Fail ___________
- Standalone: Pass/Fail ___________

**Known Issues:**
- Safari may have stricter autoplay policies for audio
- Some ES6 features may require polyfills

**Notes:** _________________________________

---

## Section 8: Performance Tests

### Test 8.1: Compilation Speed

**Objective:** Measure compilation performance

**Steps:**
1. Create simple experiment (5 components)
2. Note time before clicking "Compile JavaScript"
3. Click compile
4. Note time when success message appears
5. Calculate duration

**Results:**
- Start time: ___________
- End time: ___________
- Duration: ___________ ms

**Expected:** < 1 second

**Pass/Fail:** ___________

---

### Test 8.2: Large Experiment Compilation

**Objective:** Test performance with many components

**Steps:**
1. Create experiment with 20+ components
2. Compile to JavaScript
3. Measure time
4. Check browser responsiveness

**Results:**
- Compilation time: ___________ seconds
- Browser froze?: Yes/No ___________
- Generated code size: ___________ KB

**Expected:** < 3 seconds, no freeze

**Pass/Fail:** ___________

---

### Test 8.3: Preview Load Time

**Objective:** Measure iframe loading performance

**Steps:**
1. Compile experiment
2. Go to JavaScript Preview tab
3. Click "Run Preview"
4. Note time until experiment visible

**Results:**
- Load time: ___________ ms

**Expected:** < 500ms

**Pass/Fail:** ___________

---

### Test 8.4: Export Generation Speed

**Objective:** Measure ZIP generation performance

**Steps:**
1. Compile experiment
2. Click "Export ZIP"
3. Measure time until download starts

**Results:**
- Export time: ___________ ms
- ZIP file size: ___________ KB

**Expected:** < 200ms

**Pass/Fail:** ___________

---

## Section 9: Console Error Checks

### Test 9.1: Browser Console Errors

**Objective:** Verify no JavaScript errors during normal operation

**Steps:**
1. Open browser DevTools (F12)
2. Go to Console tab
3. Clear console
4. Perform these actions:
   - Open builder
   - Add component
   - Edit properties
   - Compile to JavaScript
   - Run preview
   - Export ZIP
5. Review console for errors

**Expected Result:**
- No red error messages
- Warnings (yellow) are acceptable
- Info messages (blue) are acceptable

**Errors Found:**
- Count: ___________
- Details: _________________________________

**Pass/Fail:** ___________

---

### Test 9.2: Network Tab Verification

**Objective:** Check for failed API requests

**Steps:**
1. Open DevTools → Network tab
2. Filter to XHR/Fetch
3. Perform compilation and export
4. Check for red (failed) requests

**Expected Result:**
- All requests return 200 or 202
- No 400/500 errors
- Response times reasonable (< 2 seconds)

**Failed Requests:**
- Count: ___________
- URLs: _________________________________

**Pass/Fail:** ___________

---

## Section 10: Accessibility Tests

### Test 10.1: Keyboard Navigation

**Objective:** Test keyboard-only navigation

**Steps:**
1. Use Tab key to navigate builder
2. Use Enter/Space to interact with buttons
3. Verify focus indicators visible

**Expected Result:**
- Can navigate entire interface with keyboard
- Focus indicators clearly visible
- Logical tab order

**Pass/Fail:** ___________

---

### Test 10.2: Screen Reader Compatibility (Optional)

**Objective:** Basic screen reader testing

**Steps:**
1. Enable screen reader (NVDA, JAWS, or VoiceOver)
2. Navigate builder interface
3. Listen to announcements

**Expected Result:**
- Component names announced
- Buttons have clear labels
- Form fields have labels

**Pass/Fail:** ___________

---

## Test Results Summary

### Overall Statistics

**Total Tests:** 50+
**Tests Passed:** ___________
**Tests Failed:** ___________
**Tests Skipped:** ___________

**Pass Rate:** ___________% (Target: > 95%)

### Critical Failures

List any critical issues that prevent core functionality:

1. ________________________________
2. ________________________________
3. ________________________________

### Non-Critical Issues

List minor issues or enhancements:

1. ________________________________
2. ________________________________
3. ________________________________

### Browser Compatibility Summary

| Browser | Version | Status | Notes |
|---------|---------|--------|-------|
| Chrome | ___ | Pass/Fail | __________ |
| Firefox | ___ | Pass/Fail | __________ |
| Safari | ___ | Pass/Fail | __________ |
| Edge | ___ | Pass/Fail | __________ |

### Performance Summary

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Compilation (5 components) | < 1s | ___s | _______ |
| Compilation (20 components) | < 3s | ___s | _______ |
| Preview load | < 500ms | ___ms | _______ |
| Export generation | < 200ms | ___ms | _______ |

### Component Test Results

| Component | Compile | Preview | Export | Overall |
|-----------|---------|---------|--------|---------|
| TextStim | P/F | P/F | P/F | _______ |
| Rect | P/F | P/F | P/F | _______ |
| Circle | P/F | P/F | P/F | _______ |
| Polygon | P/F | P/F | P/F | _______ |
| ImageStim | P/F | P/F | P/F | _______ |
| Keyboard | P/F | P/F | P/F | _______ |
| Mouse | P/F | P/F | P/F | _______ |
| Sound | P/F | P/F | P/F | _______ |
| Tone | P/F | P/F | P/F | _______ |
| Microphone | P/F | P/F | P/F | _______ |
| Code | P/F | P/F | P/F | _______ |
| Break | P/F | P/F | P/F | _______ |
| If | P/F | P/F | P/F | _______ |
| Loop | P/F | P/F | P/F | _______ |
| Routine | P/F | P/F | P/F | _______ |

---

## Recommendations

Based on testing results, list recommendations for:

### High Priority Fixes
1. ________________________________
2. ________________________________
3. ________________________________

### Medium Priority Improvements
1. ________________________________
2. ________________________________
3. ________________________________

### Low Priority Enhancements
1. ________________________________
2. ________________________________
3. ________________________________

---

## Sign-Off

**Tester Name:** _______________________

**Test Date:** _______________________

**Test Duration:** _______________________

**Environment:**
- Backend Version: _______________________
- Frontend Version: _______________________
- Database Version: _______________________

**Overall Assessment:**
- [ ] Ready for production
- [ ] Ready with minor fixes
- [ ] Requires significant work
- [ ] Not ready for production

**Additional Comments:**

___________________________________________________________
___________________________________________________________
___________________________________________________________
___________________________________________________________

---

**End of Manual Testing Guide**

Generated: 2025-11-28
LICS Project - Lab Instrument Control System
PsychoPy/PsychoJS Integration Testing
