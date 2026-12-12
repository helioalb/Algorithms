def soma(a)
  if a.length == 1
    return a[0]
  end

  a[0] + soma(a[1..-1])
end

puts soma([2,4,6])

