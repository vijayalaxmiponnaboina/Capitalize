class Solution:
    def capitalizeTitle(self, title: str) -> str:
        words=title.split()
        for i in range(len(words)):
            w_len=len(words[i])
            if w_len<=2:
                words[i]=words[i].lower()
            else:
                words[i]=words[i].capitalize()
        return " ".join(words)