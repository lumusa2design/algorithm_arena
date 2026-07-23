def friendly_numbers(n, other=0):
    sums = []
    for number in (n, other):
        divisors = []
        for i in range(1, number):
            if number % i == 0:
                divisors.append(i)
                yield {'values': list(divisors), 'message': f'Divisor propio de {number}: {i}'}
        sums.append(sum(divisors))
    result = n != other and sums[0] == other and sums[1] == n
    yield {'values': sums, 'result': result,
           'message': f'Sumas: {sums[0]} y {sums[1]}. ' + ('Son amigos' if result else 'No son amigos'), 'done': True}
