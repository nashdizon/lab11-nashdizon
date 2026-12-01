# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):

    # create the async function that doubles the number
    # loop through each number in the list and put it in coros
    # use gather to run all of them concurrently
    # return the list


    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n):
        await asyncio.sleep(0)
        return n*2
    
    coros = [double(n) for n in numbers]
    results = await asyncio.gather(*coros)
    return results


async def fastest(jobs):
    # Outline:
    #   ...
    # create async function that waits for delay then returns label
    # create a list of all the coro objects for each label and delay in jobs
    # since as_completed() returns the results as they finish, get the first one that it returns
    # wait for that job and return the label

    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    coros = [run_job(label, delay) for label, delay in jobs]
    winner = next(iter(asyncio.as_completed(coros))) # gets the first
    return await winner




def echo_once(host, port, message):
    # Outline:
    # Open TCP socket with 'with'
    # connect to the host and port
    # encode the message and send it
    # receive the message and decode it then return it

    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port)) # blocking
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()

def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
