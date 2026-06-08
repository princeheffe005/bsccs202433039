def lfsr(seed, taps, length):
    state = seed
    result = []

    for _ in range(length):
        xor = 0
        for t in taps:
            xor ^= state[t]

        result.append(state[-1])
        state = [xor] + state[:-1]

    return result


seed = [1, 0, 0, 1]
taps = [0, 1]

output = lfsr(seed, taps, 10)

print("Generated Pseudorandom Sequence:")
print("".join(map(str, output)))

def randomness_test(sequence):
    ones = sequence.count(1)
    zeros = sequence.count(0)

    print("Randomness Analysis:")
    print("Ones:", ones)
    print("Zeros:", zeros)


randomness_test(output)

def rc4(key, text):
    S = list(range(256))
    j = 0

    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    i = j = 0
    result = []

    for char in text:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        result.append(chr(ord(char) ^ K))

    return "".join(result)


encrypted = rc4([1,2,3,4], "HELLO")

print("RC4 Output:", encrypted)

import time

start = time.time()
rc4([1,2,3,4], "HELLOCRYPTO"*1000)
end = time.time()

print("Encryption Time:", end - start, "seconds")