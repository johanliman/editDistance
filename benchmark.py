#! /usr/bin/env python3

import argparse
import editdistance
import datetime
import random
import string
import time

# hardcode the random number seed so that timing data is reproducible
SEED = 533

def random_string(alphabet, length):
    character_list = random.choices(alphabet, k=length)
    string = ''.join(character_list)
    return string

def benchmark(n: int, brute_force: bool):
    if brute_force:
        algorithm_name = 'brute force'
    else:
        algorithm_name = 'dynamic programming'
    print(f'benchmarking {algorithm_name} algorithm with n={n}...')

    alphabet = '01'
    start = random_string(alphabet, n)
    end   = random_string(alphabet, n)

    # start performance timer
    timer_start = time.perf_counter()

    # run algorithm
    if brute_force:
        solution = editdistance.brute_force_edit(alphabet, start, end)
    else:
        solution = editdistance.dynamic_edit(start, end)

    # stop timer
    timer_end = time.perf_counter()

    elapsed_time = timer_end - timer_start

    print(f'solution has {len(solution)} operations')
    print(f'elapsed time = {elapsed_time} seconds')

def main():
    parser = argparse.ArgumentParser(
        prog='benchmark.py',
        description='Run circulation manager benchnmark and collect runtime data'
    )
    parser.add_argument('-b', '--bruteforce', action='store_true')
    parser.add_argument('-o', '--dynamic', action='store_true')
    parser.add_argument('n')

    args = parser.parse_args()

    if args.bruteforce and args.dynamic:
        print('error: supply only one of --bruteforce and --dynamic, not both')
        return 1
    
    if (not args.bruteforce) and (not args.dynamic):
        print('error: supply one of --bruteforce or --dynamic')
        return 1
    
    try:
        n = int(args.n)
    except ValueError:
        print(f'error: n must be an int, but found "{args.n}"')
        return 1
    if n <= 0:
        print(f'error: n must be positive, but found {n}')
        return 1
    
    benchmark(n, args.bruteforce)

if __name__ == '__main__':
    main()
