class Solution:

    def encode(self, strs: List[str]) -> str:
            new =""
            for i in strs:
                new=new+str(len(i))+"#"+i
            return new
    def decode(self, s: str) -> List[str]:
            l=[]
            while len(s)>0:
                hashis = s.find("#")
                length = int(s[:hashis])  
                l.append(s[hashis+1:hashis+length+1])
                s=s[hashis+length+1:]
            return l