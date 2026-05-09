Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #STRIDING
>>> A="DATA SCIENCE"
>>> A[::1]
'DATA SCIENCE'
>>> A[::]
'DATA SCIENCE'
>>> A[::2]
'DT CEC'
>>> #[A:B:C] IS STRIDING
>>> A="CLOUD COMPUTING"
>>> A[::3]
'CUCPI'
>>> A[::5]
'C U'
>>> A[::7]
'COG'
>>> A[::4]
'CDMI'
>>> A{1:6]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
>>> A[1:6]
'LOUD '
>>> A[5:]
' COMPUTING'
>>> A[:9]
'CLOUD COM'
>>> A[7:12]
'OMPUT'
>>> A="MACHINE LEARNING"
>>> A[1:7:2]
'AHN'
>>> A[2:14:3]
'CNLR'
>>> A[3:15:5]
'HLI'
>>> A[5:12:2]
'N ER'
>>> #NEGATIVE SCLING
>>> A="PYTHON COURSE"
>>> A[-2:-12:-4]
'SCH'
>>> A[-3:-13:-5]
'RN'
>>> A[-5:-11:-2]
'O O'
>>> A[::-1]
'ESRUOC NOHTYP'
>>> A[::1]
'PYTHON COURSE'
>>> A[::-1]
'ESRUOC NOHTYP'
