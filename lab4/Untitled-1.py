with open('notes.txt', 'w') as f:
    f.write('python\njava\nc++')

with open('notes.txt', 'r') as f:
    data = f.read()
    print('Type:', type(data))
    print(data)

with open('notes.txt', 'r') as f:
    print('First 6:', f.read(6))
    print('Next 5:', f.read(5))