decode takes raw bytes and convert them into character 

but bytes.hex takes raw bytes and convert them into hex string(that means their hex value)

data = b"ABC"
print(data.decode("utf-8"))
# 'ABC'

weird = b"\xff"
print(weird.decode("latin1"))   # 'ÿ'



data = b"\xff"

print(data.hex())              # 'ff'
print(data.decode("latin1"))   # 'ÿ'


bytes object always ASCII value(a-z, A-Z, 0-9 and non printable value gula hex pair of hex e convert kore)


num = 10
byte_rep = num.to_bytes(2, 'little')
print(byte_rep)

little indian - lsb first
big indian - vice versa

2 = number of bytes to represent it "num" to byte object

10 ascii = \n

so the answer = b'\n\x00'

\x00 because 2 bytes required to represent this "num"

int.from_bytes(b'\x00\x01', "little") because int e convert korte hole i have to know what is the base bytes object e base 256 and its in the little indian format msb last e ase.
For b'\x00\x01' (little-endian):

First byte (LSB) = 0x00 → 0 × 256^0 = 0

Second byte (MSB) = 0x01 → 1 × 256^1 = 256

Add them up → 256.
