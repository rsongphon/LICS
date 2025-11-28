#!/usr/bin/env python3
"""
Test script for Phase 5: Audio Component JavaScript Templates
Tests sound.js.j2, tone.js.j2, and microphone.js.j2
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

def test_audio_components():
    """Test all Phase 5 audio component templates"""

    print("=" * 60)
    print("Testing Phase 5 Audio Component Templates:")
    print("=" * 60)

    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    # Define test components with properties
    components = [
        ('sound', {
            'sound': 'audio/beep.wav',
            'duration': 2.0,
            'volume': 0.8,
            'loops': 0,
            'stereo': True,
            'hamming': True,
            'sampleRate': 44100,
            'preLoad': True,
            'startTime': 0.0
        }),
        ('tone', {
            'frequency': 440,  # A4 note
            'duration': 1.0,
            'volume': 0.5,
            'loops': 0,
            'stereo': True,
            'hamming': True,
            'sampleRate': 44100,
            'waveform': 'sine',
            'startTime': 0.0
        }),
        ('microphone', {
            'startTime': 0.0,
            'duration': 5.0,
            'channels': 2,
            'sampleRate': 48000,
            'saveRecording': True,
            'outputFile': 'recording.wav',
            'transcribe': True,
            'transcriptionLanguage': 'en-US',
            'maxRecordingSize': 24000,
            'deviceIndex': 0
        }),
    ]

    results = []

    for comp_type, props in components:
        print(f"\n✓ Testing {comp_type} component...")

        # Create test node
        node = {
            'id': f'{comp_type}1',
            'type': comp_type,
            'data': {'label': f'test_{comp_type}'}
        }

        try:
            # Render the component
            rendered = compiler._render_component(node, props)

            # Parse into sections
            sections = compiler._parse_js_component_code(rendered)

            # Verify sections exist
            has_init = len(sections['init_code']) > 0
            has_frame = len(sections['frame_code']) > 0
            has_end = len(sections['end_code']) > 0

            init_lines = len([l for l in sections['init_code'].split('\n') if l.strip()])
            frame_lines = len([l for l in sections['frame_code'].split('\n') if l.strip()])
            end_lines = len([l for l in sections['end_code'].split('\n') if l.strip()])

            # Verify component-specific code patterns
            if comp_type == 'sound':
                has_sound_init = 'sound.Sound' in sections['init_code']
                has_play = '.play()' in sections['frame_code']
                has_stop = '.stop()' in sections['end_code']
                has_volume = 'setVolume' in sections['init_code']

                specific_ok = has_sound_init and has_play and has_stop and has_volume
                specific_msg = f"sound init:{has_sound_init} play:{has_play} stop:{has_stop} volume:{has_volume}"

            elif comp_type == 'tone':
                has_tone_init = 'sound.Sound' in sections['init_code']
                has_frequency = 'Frequency in Hz' in sections['init_code'] or '440' in sections['init_code']
                has_play = '.play()' in sections['frame_code']
                has_stop = '.stop()' in sections['end_code']

                specific_ok = has_tone_init and has_frequency and has_play and has_stop
                specific_msg = f"tone init:{has_tone_init} freq:{has_frequency} play:{has_play} stop:{has_stop}"

            elif comp_type == 'microphone':
                has_mic_init = 'sound.Microphone' in sections['init_code']
                has_start = '.start()' in sections['frame_code']
                has_stop_record = '.stop()' in sections['end_code']
                has_transcribe = 'transcription' in sections['end_code']

                specific_ok = has_mic_init and has_start and has_stop_record
                specific_msg = f"mic init:{has_mic_init} start:{has_start} stop:{has_stop_record} transcribe:{has_transcribe}"

            status = "✅ PASS" if (has_init and has_frame and has_end and specific_ok) else "❌ FAIL"
            print(f"  {status}: {comp_type:12} - init:{has_init} frame:{has_frame} end:{has_end}")
            print(f"             Lines: init={init_lines} frame={frame_lines} end={end_lines}")
            print(f"             {specific_msg}")

            results.append({
                'component': comp_type,
                'passed': has_init and has_frame and has_end and specific_ok,
                'init': has_init,
                'frame': has_frame,
                'end': has_end
            })

        except Exception as e:
            print(f"  ❌ FAIL: {comp_type} - Error: {e}")
            results.append({
                'component': comp_type,
                'passed': False,
                'error': str(e)
            })

    # Summary
    print("\n" + "=" * 60)
    passed = sum(1 for r in results if r['passed'])
    total = len(results)
    print(f"Results: {passed}/{total} components passing")
    print("=" * 60)

    if passed == total:
        print("\n✅ All Phase 5 audio component templates created successfully!")
        print("\nPhase 5 Status: COMPLETE")
        print("- sound.js.j2: ✅ Implemented and tested")
        print("- tone.js.j2: ✅ Implemented and tested")
        print("- microphone.js.j2: ✅ Implemented and tested")
    else:
        print("\n⚠️ Some components have issues")
        for r in results:
            if not r['passed']:
                print(f"  - {r['component']}: {r.get('error', 'Missing sections')}")

    return passed == total

if __name__ == '__main__':
    success = test_audio_components()
    sys.exit(0 if success else 1)
