# transpose_notes.py
# Simple Python script to transpose musical notes up or down by a given number of semitones.

notes = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

def transpose(note, steps):
    """
    Transpose a note up or down by a number of semitones.
    
    Args:
        note (str): The starting note (e.g. 'C', 'D#', 'A').
        steps (int): Number of semitones to shift (+ for up, - for down).
        
    Returns:
        str: The transposed note.
    """
    note = note.upper()
    if note not in notes:
        return f"Invalid note: {note}"
    index = (notes.index(note) + steps) % len(notes)
    return notes[index]

# Example usage:
if __name__ == "__main__":
    print("🎶 Note Transposer 🎶")
    note = input("Enter a note (e.g. C, D#, A): ").strip()
    steps = int(input("Enter number of semitones to transpose (+/-): "))
    print(f"Transposed note: {transpose(note, steps)}")
