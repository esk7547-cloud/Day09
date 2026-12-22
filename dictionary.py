from IPython.display import Audio, display
# from IPython.display import HTML, display
# import sys
# import importlib.util



MockTest = [
    {'Anouncement': ['2회까지 반복 청취할 수 있습니다.', '음원을 재생하려면 왼쪽의 재생 버튼(▶️)을 누르세요.']},
    {'Question Number': '1'},
    {'Question': 'Dolphins are (           ) whales.'},
    {'Selection number': ['related', 'related to', 'relatable', 'relative to']},
    {'VScript_btn': 'View script'},
    {'Script': 'Dolphins are related to whales.'},
    {'Answer_btn': 'Ans & Exp'},
    {'AnsExp': ['정답:', '(2)', 'related to', 'be related to~:', '~와 관련이 있다.']},
    {'Speaker': 'Q01.mp3' }
]

print()
for n in range(len(MockTest[0]['Anouncement'])):
    anouncementTxt = MockTest[0]['Anouncement'][n]
    print(anouncementTxt)

display(Audio(filename=MockTest[8]['Speaker'], autoplay=False))

# display(HTML('<audio controls loop src="Q01.mp3"></audio>'))

print()

questionNum = MockTest[1]['Question Number']
question = MockTest[2]['Question']
print(f"{questionNum}. {question}")
print()

for count, selection in enumerate(MockTest[3]['Selection number'], start=1):
    print(f"({count}) {selection}")
print()

scriptBtn = MockTest[4]['VScript_btn']
script = MockTest[5]['Script']
print(f"❇️ {scriptBtn}")
print(f"   [{script}]")

print()
ansBtn = MockTest[6]['Answer_btn']
ansExp = MockTest[7]['AnsExp']
print(f"❇️ {ansBtn}")
print(f"    {" ".join(ansExp[:3])}")
print(f"         {" ".join(ansExp[3:])}")