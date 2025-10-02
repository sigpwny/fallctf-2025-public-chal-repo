import hashlib

nices = []
niceset = set()
means = []
meanset = set()

nice_start = "Happy birthday, Akhil!"
mean_start = "I hate you, Akhil!"

i = 0
while True:
    nice_msg = nice_start + str(i)
    mean_msg = mean_start + str(i)

    nice_hash = hashlib.sha256(nice_msg.encode()).hexdigest()[-12:]
    mean_hash = hashlib.sha256(mean_msg.encode()).hexdigest()[-12:]

    nices.append(nice_hash)
    niceset.add(nice_hash)
    means.append(mean_hash)
    meanset.add(mean_hash)

    if nice_hash in meanset:
        print("Nice:", nice_msg)
        print("Mean:", mean_start + str(means.index(nice_hash)))
        print("Hash suffix:", nice_hash)
        break
    
    if mean_hash in niceset:
        print("Nice:", nice_start + str(nices.index(mean_hash)))
        print("Mean:", mean_msg)
        print("Hash suffix:", mean_hash)
        break

    i += 1