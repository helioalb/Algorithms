def mdc(a, b)
  if a == b
    return a
  end

  if a > b
    return mdc(a-b, b)
  end

  mdc(a, b-a)
end

puts mdc(1680, 640)

