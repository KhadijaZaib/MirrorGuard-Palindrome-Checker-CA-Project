"""Offline assembly-level check. NOT the runtime backend or a native CPU Sim test."""
from pathlib import Path
from server import parse_result
from xml.etree import ElementTree as ET
ROOT=Path(__file__).parent

def load():
    program=[]; labels={}
    for line in (ROOT/'processor/Web_Checker.a').read_text().splitlines():
        line=line.split(';')[0].strip()
        if not line: continue
        if ':' in line:
            label,line=line.split(':',1); labels[label]=len(program); line=line.strip()
        if not line: continue
        op,*args=line.split()
        if op=='.data': program.extend([int(args[1])]*int(args[0]))
        else: program.append((op,*args))
    assert labels['RESULT']==102 and labels['PTR_F']==98 and len(program)==320
    return program+[0]*(4096-len(program)),labels

def reference(frame):
    ram,labels=load(); pc=acc=z=0; spa=512; spb=768; inp=iter(frame); output=[]
    for _ in range(20000):
        op,*args=ram[pc]; pc+=1
        a=labels[args[0]] if args and args[0] in labels else int(args[0]) if args else 0
        if op=='LOADI': acc=a
        elif op=='LOAD': acc=ram[a]
        elif op=='LOADX': acc=ram[ram[a]&4095]
        elif op=='STORE': ram[a]=acc
        elif op=='INC': ram[a]=(ram[a]+1)&65535
        elif op=='SUB': acc=(acc-ram[a])&65535; z=int(acc==0)
        elif op=='XOR': acc=acc^ram[a]; z=int(acc==0)
        elif op=='JMP': pc=a
        elif op=='JZ': pc=a if z else pc
        elif op=='JNZ': pc=a if not z else pc
        elif op=='PUSHA': ram[spa]=acc; spa+=1
        elif op=='PUSHB': ram[spb]=acc; spb+=1
        elif op=='POPA': spa-=1; acc=ram[spa]
        elif op=='POPB': spb-=1; acc=ram[spb]
        elif op=='SYS':
            if a==0: return ram[102],output
            if a==1: acc=ord(next(inp)); ram[ram[98]]=acc
            if a==2: output.append(acc)
            if a==3: assert acc==10
        else: raise AssertionError(op)
    raise AssertionError('Instruction limit')

if __name__=='__main__':
    cases=[('madam#',0),('hello#',1),('abba#',0),('Aa#',1),('#',0),('a#',0),('abca#',1),('12344321#',0),('12349321#',1),(' a #',0),('x'*63+'#',0),('x'*64,2)]
    for frame,expected in cases:
        result,output=reference(frame); assert result==expected and output==[expected],(frame,result,output); print(repr(frame), '=>',result,'PASS')
    for name in ['Palindrome16_Interactive.cpu','Palindrome_Hardware.circ']: ET.parse(ROOT/'processor'/name)
    assert parse_result('Enter Inputs, the first of which must be an Ascii character: Output:  0\r\n')==0
    assert parse_result('Output: 1\n')==1
    try: parse_result('no result')
    except ValueError: pass
    else: raise AssertionError('missing result accepted')
    print('12/12 assembly reference cases passed; XML and output parser checked. Native Java engine not tested.')
