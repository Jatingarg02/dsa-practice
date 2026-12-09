class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        note_count = {}
        magazine_count = {}
        for char in  ransomNote:
            note_count[char] = note_count.get(char, 0) + 1
        for char in  magazine:
            magazine_count[char] = magazine_count.get(char, 0) + 1
        
        for char, needed in note_count.items():
            available = magazine_count.get(char, 0)
            if available < needed:
                return False  
        return True
        