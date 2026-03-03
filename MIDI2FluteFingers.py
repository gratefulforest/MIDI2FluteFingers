import sys
import os
from mido import MidiFile
from reportlab.pdfgen import canvas

notemask = [15021, 15013, 15009, 15025, 14993, 14865, 14385,
14353, 15377, 12305, 8721, 8209, 8208, 16, 6817, 6833, 14993,
14865, 14385, 14353, 15377, 12305, 8721, 8209, 8208, 16, 6161,
16049, 12945, 10769, 10289, 14352, 7184, 4625, 769, 10305, 15872]

def main():
	if len(sys.argv) < 2:
		print("Don't open this program directly, but drag a MIDI file onto it.")
		input("Press Enter to exit...")
		return
	midi = MidiFile(sys.argv[1])
	name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
	timings = {}
	time = 0
	for msg in midi:
		time += msg.time
		if msg.type == 'note_on' and msg.velocity > 0:
			if time not in timings:
				timings[time] = []
			timings[time].append(msg.note)
	notes = []
	for time in timings.keys():
		highest = max(timings[time])
		conflict = len(timings[time]) > 1
		transposed = 0
		while highest < 60:
			highest += 12
			transposed += 1
		while highest > 96:
			highest -= 12
			transposed -= 1
		notes.append((highest, transposed, conflict))
	page = canvas.Canvas(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), name + ".pdf"))
	page.setTitle(name)
	y = 787
	page.setFont("Helvetica", 18)
	page.drawCentredString(page._pagesize[0] / 2.0, y, name)
	y -= 76
	column = -1
	pagenum = 1
	page.setFont("Helvetica", 9)
	page.drawCentredString(page._pagesize[0] / 2.0, 40, str(pagenum))
	page.drawRightString(page._pagesize[0] - 37, page._pagesize[1] - 36, "(left-to-right order)")
	for note, transposed, conflict in notes:
		column += 1
		if column >= 3:
			column = 0
			y -= 53
			if y - 53 < 7.0:
				page.showPage()
				pagenum += 1
				page.setFont("Helvetica", 9)
				page.drawCentredString(page._pagesize[0] / 2.0, 40, str(pagenum))
				page.drawRightString(page._pagesize[0] - 37, page._pagesize[1] - 36, name)
				y = 749
		x = 27.5 + column * 180
		page.drawImage(os.path.join(getattr(sys, "_MEIPASS", os.path.abspath(".")), "images", "flute.png"), x, y, width=180, height=53, mask='auto')
		for i in range(14):
			if ((notemask[(note - 60)] >> (14 - 1 - i)) & 1):
				page.drawImage(os.path.join(getattr(sys, "_MEIPASS", os.path.abspath(".")), "images", str(i) + ".png"), x, y, width=180, height=53, mask='auto')
		text = ""
		if transposed != 0:
			text += " (transposed " + format(transposed, "+d") + ")"
		if conflict:
			text += " (had chord)"
		page.drawString(x + 34, y + 8, text)
	page.save()
	print("Created:", os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), name + ".pdf"))
	input("Press Enter to exit...")

if __name__ == "__main__":
	main()
