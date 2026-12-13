import importlib
import random
import unittest


class DifferentialTests(unittest.TestCase):

    def test_sort_adaptive_sort(self):
        algorithm = getattr(importlib.import_module('sorting.adaptive_sort'), 'adaptive_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_bead_sort(self):
        algorithm = getattr(importlib.import_module('sorting.bead_sort'), 'bead_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(0, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_bitonic_sort(self):
        algorithm = getattr(importlib.import_module('sorting.bitonic_sort'), 'bitonic_sort')
        rng = random.Random(2026)
        for length in (0, 1, 2, 4, 8, 16):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_bubble_sort(self):
        algorithm = getattr(importlib.import_module('sorting.bubble_sort'), 'bubble_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_bucket_sort(self):
        algorithm = getattr(importlib.import_module('sorting.bucket_sort'), 'bucket_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_cocktail_sort(self):
        algorithm = getattr(importlib.import_module('sorting.cocktail_sort'), 'cocktail_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_comb_sort(self):
        algorithm = getattr(importlib.import_module('sorting.comb_sort'), 'comb_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_counting_sort(self):
        algorithm = getattr(importlib.import_module('sorting.counting_sort'), 'counting_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_cycle_sort(self):
        algorithm = getattr(importlib.import_module('sorting.cycle_sort'), 'cycle_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_gnome_sort(self):
        algorithm = getattr(importlib.import_module('sorting.gnome_sort'), 'gnome_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_heap_sort(self):
        algorithm = getattr(importlib.import_module('sorting.heap_sort'), 'heap_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_insertion_sort(self):
        algorithm = getattr(importlib.import_module('sorting.insertion_sort'), 'insertion_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_merge_sort(self):
        algorithm = getattr(importlib.import_module('sorting.merge_sort'), 'merge_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_odd_even_sort(self):
        algorithm = getattr(importlib.import_module('sorting.odd_even_sort'), 'odd_even_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_pancake_sort(self):
        algorithm = getattr(importlib.import_module('sorting.pancake_sort'), 'pancake_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_quick_sort(self):
        algorithm = getattr(importlib.import_module('sorting.quick_sort'), 'quick_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_radix_sort(self):
        algorithm = getattr(importlib.import_module('sorting.radix_sort'), 'radix_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_run_aware_sort(self):
        algorithm = getattr(importlib.import_module('sorting.run_aware_sort'), 'run_aware_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_selection_sort(self):
        algorithm = getattr(importlib.import_module('sorting.selection_sort'), 'selection_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_shell_sort(self):
        algorithm = getattr(importlib.import_module('sorting.shell_sort'), 'shell_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_three_way_quick_sort(self):
        algorithm = getattr(importlib.import_module('sorting.three_way_quick_sort'), 'three_way_quick_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_sort_tim_sort(self):
        algorithm = getattr(importlib.import_module('sorting.tim_sort'), 'tim_sort')
        rng = random.Random(2026)
        for length in range(17):
            for _ in range(8):
                values = [rng.randint(-20, 20) for _ in range(length)]
                expected = sorted(values)
                list(algorithm(values))
                self.assertEqual(values, expected)

    def test_search_binary_search(self):
        algorithm = getattr(importlib.import_module('search.binary_search'), 'binary_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_exponential_search(self):
        algorithm = getattr(importlib.import_module('search.exponential_search'), 'exponential_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_fibonacci_search(self):
        algorithm = getattr(importlib.import_module('search.fibonacci_search'), 'fibonacci_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_interpolation_search(self):
        algorithm = getattr(importlib.import_module('search.interpolation_search'), 'interpolation_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_jump_search(self):
        algorithm = getattr(importlib.import_module('search.jump_search'), 'jump_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_linear_search(self):
        algorithm = getattr(importlib.import_module('search.linear_search'), 'linear_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_sentinel_search(self):
        algorithm = getattr(importlib.import_module('search.sentinel_search'), 'sentinel_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_search_ternary_search(self):
        algorithm = getattr(importlib.import_module('search.ternary_search'), 'ternary_search')
        rng = random.Random(2026)
        for length in range(16):
            values = sorted(rng.randint(-8, 8) for _ in range(length))
            for target in range(-10, 11):
                index, _, _, status = list(algorithm(values, target))[-1]
                self.assertEqual(status, 'found' if target in values else 'not_found')
                if status == 'found':
                    self.assertEqual(values[index], target)

    def test_extended_factorial(self):
        import math
        from numeric.factorial import factorial
        for n in range(25): self.assertEqual(list(factorial(n))[-1]['result'], math.factorial(n))

    def test_extended_power(self):
        from numeric.power import power
        for a in range(9):
            for b in range(9): self.assertEqual(list(power(a,b))[-1]['result'], a**b)

    def test_extended_euclid(self):
        import math
        from numeric.euclid import euclid
        for a in range(12):
            for b in range(12): self.assertEqual(list(euclid(a,b))[-1]['result'], math.gcd(a,b))

    def test_extended_binary_conversion(self):
        from numeric.binary_conversion import binary_conversion
        for n in range(128): self.assertEqual(list(binary_conversion(n))[-1]['result'], format(n,'b'))

    def test_extended_sieve(self):
        from numeric.sieve import sieve
        for n in range(35):
            expected=[x for x in range(2,n+1) if all(x%d for d in range(2,x))]
            self.assertEqual(list(sieve(n))[-1]['result'], expected)

    def test_extended_missing_number(self):
        from numeric.missing_number import missing_number
        for n in range(25):
            for m in range(n+1): self.assertEqual(list(missing_number(n,m))[-1]['result'],m)

    def test_extended_modular_exponentiation(self):
        from numeric.modular_exponentiation import modular_exponentiation
        for a in range(6):
            for b in range(6):
                for p in range(1,6): self.assertEqual(list(modular_exponentiation(a,b,p))[-1]['result'],pow(a,b,p))

    def test_extended_count_ways(self):
        from numeric.count_ways import count_ways
        a,b=1,1
        for n in range(20):
            self.assertEqual(list(count_ways(n))[-1]['result'],a)
            a,b=b,a+b

    def test_extended_fibonacci(self):
        from numeric.fibonacci import fibonacci
        a,b=0,1
        expected=[]
        for n in range(20):
            self.assertEqual(list(fibonacci(n))[-1]['values'],expected)
            expected=expected+[a]; a,b=b,a+b

    def test_extended_lucas(self):
        from numeric.lucas import lucas
        a,b=2,1
        for n in range(20):
            self.assertEqual(list(lucas(n))[-1]['result'],a)
            a,b=b,a+b

    def test_extended_tribonacci(self):
        from numeric.tribonacci import tribonacci
        a,b,c=0,0,1
        for n in range(20):
            self.assertEqual(list(tribonacci(n))[-1]['result'],a)
            a,b,c=b,c,a+b+c

    def test_extended_maximum(self):
        from numeric.max_number import max_number
        for seed in range(15):
            result=list(max_number(20,seed))[-1]
            self.assertEqual(result['result'],max(result['values']))

    def test_extended_minimum(self):
        from numeric.min_number import min_number
        for seed in range(15):
            result=list(min_number(20,seed))[-1]
            self.assertEqual(result['result'],min(result['values']))

    def test_extended_mean(self):
        from numeric.mean import mean
        for seed in range(15):
            result=list(mean(20,seed))[-1]
            self.assertEqual(result['result'],sum(result['values'])/20)

    def test_extended_monte_carlo(self):
        from numeric.monte_carlo import monte_carlo
        for seed in range(10):
            result=list(monte_carlo(30,seed))[-1]
            self.assertEqual(result['result'],4*sum(p[2] for p in result['points'])/30)

    def test_extended_greedy_change(self):
        from numeric.greedy_change import greedy_change
        for amount in range(300):
            result=list(greedy_change(amount))[-1]['result']
            self.assertEqual(sum(result),amount)
            self.assertEqual(result,sorted(result,reverse=True))

    def test_extended_limited_change(self):
        from numeric.limited_change import limited_change
        for amount in range(50):
            for stock in range(4):
                result=list(limited_change(amount,stock))[-1]
                self.assertEqual(sum(result['result'])+result['remaining'],amount)
                self.assertTrue(all(result['result'].count(x)<=stock for x in set(result['result'])))

    def test_extended_knapsack(self):
        import itertools
        from numeric.knapsack import knapsack
        for seed in range(6):
            r=list(knapsack(15,seed))[-1]; items=r['items']
            expected=max(sum(v for (w,v),f in zip(items,flags) if f) for flags in itertools.product((0,1),repeat=5) if sum(w for (w,v),f in zip(items,flags) if f)<=15)
            self.assertEqual(r['result'],expected)

    def test_extended_unbounded_knapsack(self):
        from numeric.knapsack import knapsack
        from numeric.unbounded_knapsack import unbounded_knapsack
        for seed in range(8):
            for n in range(15): self.assertGreaterEqual(list(unbounded_knapsack(n,seed))[-1]['result'],list(knapsack(n,seed))[-1]['result'])

    def test_extended_fractional_knapsack(self):
        from numeric.knapsack import knapsack
        from numeric.fractional_knapsack import fractional_knapsack
        for seed in range(8):
            for n in range(15): self.assertGreaterEqual(list(fractional_knapsack(n,seed))[-1]['result']+1e-9,list(knapsack(n,seed))[-1]['result'])

    def test_extended_taylor(self):
        import math
        from numeric.taylor import taylor
        for x in range(4): self.assertAlmostEqual(list(taylor(35,x))[-1]['result'],math.exp(x),places=7)

    def test_extended_fourier(self):
        import math
        from numeric.fourier import fourier
        for n in range(12):
            expected=4/math.pi*sum(math.sin((2*k+1)*math.pi/6)/(2*k+1) for k in range(n))
            self.assertAlmostEqual(list(fourier(n,30))[-1]['result'],expected)

    def test_extended_logic_and(self):
        from numeric.logic_and import logic_and
        for a in range(2):
            for b in range(2): self.assertEqual(list(logic_and(a,b))[-1]['result'],bool(a and b))

    def test_extended_logic_or(self):
        from numeric.logic_or import logic_or
        for a in range(2):
            for b in range(2): self.assertEqual(list(logic_or(a,b))[-1]['result'],bool(a or b))

    def test_extended_logic_not(self):
        from numeric.logic_not import logic_not
        for a in range(2): self.assertEqual(list(logic_not(a))[-1]['result'],not bool(a))

    def test_extended_nash(self):
        from numeric.nash import nash
        for sample in (0,1):
            state=list(nash(0,sample))[-1]; game=state['game']
            for r,c in state['result']:
                self.assertGreaterEqual(game[r][c][0],game[1-r][c][0])
                self.assertGreaterEqual(game[r][c][1],game[r][1-c][1])

    def test_extended_bresenham(self):
        from numeric.bresenham import bresenham
        for x in range(-5,6):
            for y in range(-5,6):
                points=list(bresenham(x,y))[-1]['result']
                self.assertEqual(points[0],(0,0)); self.assertEqual(points[-1],(x,y))

    def test_extended_dda(self):
        from numeric.dda import dda
        for x in range(-5,6):
            for y in range(-5,6):
                points=list(dda(x,y))[-1]['result']
                self.assertEqual(points[0],(0,0)); self.assertEqual(points[-1],(x,y))

    def test_extended_cholesky(self):
        from numeric.cholesky import cholesky
        L=list(cholesky())[-1]['result']; A=[[4,12,-16],[12,37,-43],[-16,-43,98]]
        for i in range(3):
            for j in range(3): self.assertAlmostEqual(sum(L[i][k]*L[j][k] for k in range(3)),A[i][j])

    def test_extended_gauss_jordan(self):
        from numeric.gauss_jordan import gauss_jordan
        x,y,z=list(gauss_jordan())[-1]['result']
        self.assertAlmostEqual(2*x+y-z,8); self.assertAlmostEqual(-3*x-y+2*z,-11); self.assertAlmostEqual(-2*x+y+2*z,-3)

    def test_extended_conjugate_gradient(self):
        from numeric.conjugate_gradient import conjugate_gradient
        x,y=list(conjugate_gradient())[-1]['result']
        self.assertAlmostEqual(4*x+y,1); self.assertAlmostEqual(x+3*y,2)

    def test_extended_kmeans(self):
        from numeric.kmeans import kmeans
        for seed in range(8):
            r=list(kmeans(12,seed,3))[-1]
            self.assertEqual(len(r['result']),12); self.assertTrue(all(0<=x<3 for x in r['result']))

    def test_extended_simulated_annealing(self):
        from numeric.simulated_annealing import simulated_annealing
        for seed in range(10):
            r=list(simulated_annealing(20,seed))[-1]
            self.assertEqual((r['result']-7)**2,min((x-7)**2 for x in r['values']))

    def test_extended_nsga2_selection(self):
        from numeric.nsga2_selection import nsga2_selection
        for seed in range(10):
            r=list(nsga2_selection(12,seed,5))[-1]
            self.assertEqual(len(set(r['result'])),5)

    def test_extended_nsga2_evolution(self):
        from numeric.nsga2_evolution import nsga2_evolution
        for seed in range(5):
            r=list(nsga2_evolution(5,seed,8))[-1]
            self.assertEqual(len(r['result']),8); self.assertTrue(all(0<=x<=1 for x in r['result']))

    def test_extended_linear_svm(self):
        from numeric.linear_svm import linear_svm
        for seed in range(5):
            r=list(linear_svm(12,seed,5))[-1]
            self.assertEqual(len(r['result']),3); self.assertEqual(len(r['samples']),12)

    def test_extended_kalman_1d(self):
        from numeric.kalman_1d import kalman_1d
        for seed in range(10):
            r=list(kalman_1d(20,seed))[-1]
            self.assertGreater(r['variance'],0); self.assertLess(r['variance'],1)

    def test_extended_kalman_velocity(self):
        import math
        from numeric.kalman_velocity import kalman_velocity
        for seed in range(10):
            r=list(kalman_velocity(20,seed))[-1]
            self.assertTrue(all(math.isfinite(x) for x in r['result']))

    def test_extended_friendly_numbers(self):
        from numeric.friendly_numbers import friendly_numbers
        for a,b in ((220,284),(284,220),(10,20),(6,6)):
            expected=a!=b and sum(d for d in range(1,a) if a%d==0)==b and sum(d for d in range(1,b) if b%d==0)==a
            self.assertEqual(list(friendly_numbers(a,b))[-1]['result'],expected)

    def test_extended_n_queens(self):
        from search.n_queens import n_queens
        for n,expected in ((1,1),(2,0),(3,0),(4,2),(5,10),(6,4)):
            self.assertEqual(list(n_queens(n))[-1]['count'],expected)

    def test_extended_kmp(self):
        from text_algorithms.kmp import kmp
        for text in ('aaaaa','abababa','banana',''):
            for pattern in ('a','aa','aba','na','z'):
                self.assertEqual(list(kmp(text,pattern))[-1]['matches'],[i for i in range(len(text)-len(pattern)+1) if text[i:i+len(pattern)]==pattern])

    def test_extended_rabin_karp(self):
        from text_algorithms.rabin_karp import rabin_karp
        for text in ('aaaaa','abababa','banana',''):
            for pattern in ('a','aa','aba','na','z'):
                self.assertEqual(list(rabin_karp(text,pattern))[-1]['matches'],[i for i in range(len(text)-len(pattern)+1) if text[i:i+len(pattern)]==pattern])

    def test_extended_boyer_moore(self):
        from text_algorithms.boyer_moore import boyer_moore
        for text in ('aaaaa','abababa','banana',''):
            for pattern in ('a','aa','aba','na','z'):
                self.assertEqual(list(boyer_moore(text,pattern))[-1]['matches'],[i for i in range(len(text)-len(pattern)+1) if text[i:i+len(pattern)]==pattern])

    def test_extended_rot13(self):
        from text_algorithms.rot13 import rot13
        for text in ('Hello, World!','abc XYZ 123',''):
            encoded=list(rot13(text))[-1]['output']
            self.assertEqual(list(rot13(encoded))[-1]['output'],text)

    def test_extended_caesar(self):
        from text_algorithms.caesar import caesar
        for shift in range(-26,27):
            text='Hello, World! 123'
            encoded=list(caesar(text,str(shift)))[-1]['output']
            self.assertEqual(list(caesar(encoded,str(-shift)))[-1]['output'],text)

    def test_extended_huffman(self):
        from text_algorithms.huffman import huffman
        for text in ('banana','aaaa','abcdef',''):
            result=list(huffman(text))[-1]; codes=result['codes']
            self.assertEqual(result['output'],''.join(codes[c] for c in text))
            self.assertTrue(all(not codes[a].startswith(codes[b]) for a in codes for b in codes if a!=b))
