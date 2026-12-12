function soma(a) {
	if (a.length == 1)
		return a[0];

	return a[0] + soma(a.slice(1));
}

const s = soma([2,4,6]);
console.log(s);
