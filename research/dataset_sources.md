### Smoke Alarm

#### Collected recordings

1. **Wikimedia Commons**
   - File: `smoke_alarm_commons.ogg`
   - License: Public domain
   - Recording type: Synthetic or uncertain origin, based on source metadata
   - Duration: 36.754 seconds
   - Review: Electronic alarm-like beeping; authenticity as a real-world smoke alarm is uncertain.

2. **BigSoundBank Smoke Detector Alarm #1**
   - File: `ALRMElec_Smoke detector alarm (ID 0800)_BigSoundBank.com.wav`
   - License: CC0
   - Recording type: Studio sound-effect recording
   - Duration: 11.168 seconds
   - Review: Repeated electronic smoke-detector-style alarm pattern; real-world source authenticity not independently verified.

3. **BigSoundBank Smoke Detector Alarm #2**
   - File: `ALRMElec_Smoke detector alarm 2 (ID 1151)_BigSoundBank.com.wav`
   - License: CC0
   - Recording type: Studio sound-effect recording
   - Duration: 43.264 seconds
   - Review: Confirmed as a smoke-alarm sound by listening; very similar to BigSoundBank Alarm #1.

#### Processing and limitations

- All three recordings were converted to mono, 16 kHz, 16-bit PCM WAV files.
- Processed files: `smoke_alarm_commons_16k.wav`, `bigsoundbank_smoke_alarm_16k.wav`, and `bigsoundbank_smoke_alarm_2_16k.wav`.
- These recordings do not represent three highly diverse alarm types.
- The two BigSoundBank recordings sound very similar. The Commons recording has uncertain authenticity.
- Keep these recordings separate from the 250 procedurally generated AudioDet synthetic clips.

### Doorbell

Five doorbell audio recordings were collected and acoustically inspected.

| Recording | Source | License | Type |
|---|---|---|---|
| opengameart_doorbell.wav | OpenGameArt | CC0 | Synthetic |
| commons_classic_dingdong.ogg | Wikimedia Commons | Public domain | Real-world |
| commons_old_tring.ogg | Wikimedia Commons | Public domain | Real-world |
| commons_electronic_doorbell.ogg | Wikimedia Commons | CC0 | Real-world |
| commons_cheap_dingdong.ogg | Wikimedia Commons | Public domain | Real-world |

- Processing: Converted to 16 kHz, mono, 16-bit PCM WAV.
- Acoustic review: All five recordings were listened to and identified as doorbell sounds.
- Metadata: `data/additional_sounds/doorbell/doorbell_metadata.csv`
- Limitation: These are five candidate recordings, not yet a sufficiently large or diverse dataset for reliable model evaluation.
### AudioDet — Synthetic Smoke-Alarm Clips

- Source: ShantyCam, AudioDet Synthetic Smoke-Alarm Clips (Hugging Face).
- Dataset size: 250 procedurally generated smoke-alarm clips.
- Labels: All 250 clips are positive examples of `smoke_alarm`.
- Format: 16 kHz, mono, 16-bit PCM WAV; 8 seconds per clip.
- License: CC BY 4.0 (attribution: ShantyCam — AudioDet Synthetic Smoke-Alarm Clips).
- Acoustic review: Sample clip listened to and confirmed to follow the documented three-beep, long-pause pattern.
- Recording type: Fully synthetic audio generated with NumPy; not real-world smoke-detector recordings.
- Limitation: Clips are clean synthetic examples without background noise. They need environmental-noise and reverberation augmentation and should not be treated as a substitute for diverse real-world recordings.
- Metadata: Dataset README and source-level documentation.
- Note: The README describes the WAV files as float32, but the downloaded sample is 16-bit PCM. The actual downloaded format is documented here.
- Generator details: Two waveform types (approximately 3,100 Hz sine and 520 Hz band-limited square), with randomized frequency detuning, volume, beep/gap durations, and long-pause duration. Approximately half of the clips receive additional 4–9 Hz amplitude modulation.
- Pattern limitation: All clips use the same basic repeated three-beep temporal structure. Different generated files do not necessarily represent acoustically independent alarm types.

### Additional smoke-alarm recording candidates

Further source research identified these real-world Freesound recordings:

| Recording | Uploader | Duration | License | Notes |
|---|---|---:|---|---|
| Smoke detector alarm, close perspective | SpliceSound | 16.039 s | CC0 | Close-range recording |
| Smoke detector alarm, distant perspective | SpliceSound | 16.057 s | CC0 | Recorded from a neighboring room |
| Smoke alarm | opalmirage | 24.853 s | CC0 | Uploader describes an actual household alarm |
| Smoke alarm.wav | jess90 | 32.290 s | CC0 | Uploader describes their household alarm |
| Smoke detector fire alarm | Garuda1982 | 19.788 s | CC0 | Field recording |
| Smoke Detector Alarm | rayprice | 17.188 s | CC BY 3.0 | Uploader triggered and recorded their own detector |

These are candidate sources only. They have not been downloaded, converted, or acoustically reviewed for this project. Freesound requires login to download them.

Low-battery chirps must be kept separate from active smoke-alarm recordings because they represent different sound events.

### FSD50K audio download limitation

The official FSD50K audio archives are split into multiple large files. The development audio alone totals approximately 24.7 GB and requires all six archive parts to be downloaded and merged before extraction.

The metadata and ground-truth files have been obtained, and 107 Doorbell-labeled candidates were identified. However, downloading the entire audio archive solely to obtain these candidates is not currently justified. No FSD50K audio recordings have been collected or acoustically verified.

Official dataset: https://zenodo.org/records/4060432
