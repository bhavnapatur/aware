# Additional Sound Dataset Sources

## Smoke Alarm

### Collected recordings

1. **Wikimedia Commons**
   - File: `smoke_alarm_commons.ogg`
   - License: Public domain
   - Recording type: Synthetic or uncertain origin, based on the source metadata
   - Duration: 36.754 seconds
   - Review: The recording contains electronic alarm-like beeping, but it is unclear whether it comes from an actual smoke detector.

2. **BigSoundBank Smoke Detector Alarm #1**
   - File: `ALRMElec_Smoke detector alarm (ID 0800)_BigSoundBank.com.wav`
   - License: CC0
   - Recording type: Studio sound-effect recording
   - Duration: 11.168 seconds
   - Review: The recording contains a repeated electronic alarm pattern similar to a smoke detector. Its real-world authenticity has not been independently verified.

3. **BigSoundBank Smoke Detector Alarm #2**
   - File: `ALRMElec_Smoke detector alarm 2 (ID 1151)_BigSoundBank.com.wav`
   - License: CC0
   - Recording type: Studio sound-effect recording
   - Duration: 43.264 seconds
   - Review: I listened to the recording and confirmed that it sounds like a smoke alarm. However, it is very similar to the first BigSoundBank recording.

### Processing and limitations

- All three recordings were converted to mono, 16 kHz, 16-bit PCM WAV files.
- Processed files: `smoke_alarm_commons_16k.wav`, `bigsoundbank_smoke_alarm_16k.wav`, and `bigsoundbank_smoke_alarm_2_16k.wav`.
- These recordings do not represent three highly diverse alarm types.
- The two BigSoundBank recordings sound very similar, and the Wikimedia Commons recording has uncertain authenticity.
- These recordings are kept separate from the 250 procedurally generated AudioDet clips.

## Doorbell

I collected and listened to five doorbell recordings to check that they matched the intended sound category.

| Recording | Source | License | Type |
|---|---|---|---|
| opengameart_doorbell.wav | OpenGameArt | CC0 | Synthetic |
| commons_classic_dingdong.ogg | Wikimedia Commons | Public domain | Real-world |
| commons_old_tring.ogg | Wikimedia Commons | Public domain | Real-world |
| commons_electronic_doorbell.ogg | Wikimedia Commons | CC0 | Real-world |
| commons_cheap_dingdong.ogg | Wikimedia Commons | Public domain | Real-world |

- Processing: All five recordings were converted to 16 kHz, mono, 16-bit PCM WAV files.
- Acoustic review: I listened to all five recordings and identified them as doorbell sounds.
- Metadata: `data/additional_sounds/doorbell/doorbell_metadata.csv`
- Limitation: These five recordings are a starting point, but they are not enough to create a sufficiently large or diverse dataset for reliable model evaluation.

## AudioDet: Synthetic Smoke-Alarm Clips

- Source: ShantyCam, AudioDet Synthetic Smoke-Alarm Clips (Hugging Face).
- Dataset size: 250 procedurally generated smoke-alarm clips.
- Labels: All 250 clips are positive examples of `smoke_alarm`.
- Format: 16 kHz, mono, 16-bit PCM WAV; 8 seconds per clip.
- License: CC BY 4.0 (attribution: ShantyCam — AudioDet Synthetic Smoke-Alarm Clips).
- Acoustic review: I listened to a sample clip and confirmed that it follows the documented three-beep, long-pause pattern.
- Recording type: Fully synthetic audio generated with NumPy. These are not recordings of real smoke detectors.

### Generator details and limitations

The generator uses two waveform types: an approximately 3,100 Hz sine wave and a 520 Hz band-limited square wave. It also varies the frequency, volume, beep and gap durations, and long-pause duration. Approximately half of the clips include additional 4–9 Hz amplitude modulation.

There are a few limitations to keep in mind:

- All clips follow the same basic repeated three-beep pattern.
- The recordings are clean synthetic examples without background noise.
- Different generated files do not necessarily represent different real-world alarm types.
- The clips would need environmental-noise and reverberation augmentation to better represent real environments.
- They should not be treated as a replacement for a diverse collection of real-world recordings.

**Metadata:** The dataset README and source-level documentation contain additional information about the generator.

**Format note:** The original README describes the WAV files as float32, but the downloaded sample is 16-bit PCM. This documentation reflects the actual format of the downloaded audio.

## Additional Smoke-Alarm Recording Candidates

I also found several possible real-world smoke-alarm recordings on Freesound that could be used to expand the dataset.

| Recording | Uploader | Duration | License | Notes |
|---|---|---:|---|---|
| Smoke detector alarm, close perspective | SpliceSound | 16.039 s | CC0 | Close-range recording |
| Smoke detector alarm, distant perspective | SpliceSound | 16.057 s | CC0 | Recorded from a neighboring room |
| Smoke alarm | opalmirage | 24.853 s | CC0 | Uploader describes an actual household alarm |
| Smoke alarm.wav | jess90 | 32.290 s | CC0 | Uploader describes their household alarm |
| Smoke detector fire alarm | Garuda1982 | 19.788 s | CC0 | Field recording |
| Smoke Detector Alarm | rayprice | 17.188 s | CC BY 3.0 | Uploader triggered and recorded their own detector |

I found these recordings as possible additions, but none have been downloaded, converted, or acoustically reviewed for this project. Freesound requires users to log in before downloading them.

Low-battery chirps should be kept separate from active smoke-alarm recordings because they represent different sound events.

## FSD50K Audio Download Limitation

I also looked into using FSD50K to find additional doorbell recordings.

The official audio archives are split into multiple large files. The development audio alone totals approximately 24.7 GB, and all six archive parts are needed before the files can be merged and extracted.

I obtained the metadata and ground-truth files and identified 107 recordings labeled as Doorbell. However, I decided not to download the entire archive just to access these recordings.

No FSD50K audio recordings have been downloaded or acoustically verified for this project.

**Official dataset:** https://zenodo.org/records/4060432