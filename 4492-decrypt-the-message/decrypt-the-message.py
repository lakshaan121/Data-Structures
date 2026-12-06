class Solution:
    def decryptMessage(self, s: str) -> str:
        words=s.split()
        result=[]
        for word in words:
            key=int(word.split('#')[1])
            text=word.split('#')[0]
            decrypted=""
            for ch in text:
                new_char=chr((ord(ch)-ord('a')-key)%26+ord('a'))
                decrypted+=new_char
            result.append(decrypted)
        return " ".join(result)
        