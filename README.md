# MIDI2FluteFingers

![Static Badge](https://img.shields.io/badge/language-python-%23306998) ![Static Badge](https://img.shields.io/badge/one%20click%20export-blue)

**One-Click Fingering Chart Formatter for Concert Flute**

<img width="413" height="585" alt="fingerchart" src="https://github.com/user-attachments/assets/a53dce5a-4744-4c70-88a0-5cdf5b0d3cc8" />

Features:
- Do nothing but drag a MIDI file onto the app to generate a complete, printable fingering chart.
- Automatically transposes notes to fit inside flute range or chooses highest notes on chords, leaving a message.
- Headers and page numbers keep pages organized for printing.

Instructions:
1. Unzip the windows.zip file under "Releases".
2. Drag a .midi file onto MIDI2FluteFingers.exe.
3. Open the generated .pdf file.

More Info:
- Make sure your .midi (sequence of notes) plays one note at a time (since flutes can't play chords).
- You can edit .midi files in any software of your choice; sheet music software also exports .midi.
- Uses the most standard fingering for each note, does not use alternates.
- Contains no timing information, if your midi has a drum track, that will be included (needs to be removed).
- Uses standard flute range of C4 to C7 (doesn't support B foot joint).
- Some .midi software label C4 differently, shift up or down until you get minimal transpose marks. MIDI 60 = C4.
