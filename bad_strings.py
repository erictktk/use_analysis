
# Derived state misuse = putting computed values into state via useEffect instead of computing inline or with useMemo.
# use memo preferred: -> const fullName = useMemo(() => first + " " + last, [first, last]);

""""
bad =
// Derived state misuse
useEffect(() => { setFullName(first + " " + last); }, [first, last]);
useEffect(() => { setDiscounted(price - price * discount); }, [price, discount]);
useEffect(() => { setIsAdult(age >= 18); }, [age]);""

// Stale closure
useEffect(() => {
  const id = setInterval(() => console.log(count), 1000);
  return () => clearInterval(id);
}, []);

useEffect(() => {
  fetchData(query).then(data => setResult(data));
}, []);

useEffect(() => {
  document.title = `Clicks: ${clicks}`;
}, []);
"""

bad1 = r'useEffect(() => { setFullName(first + " " + last); }, [first, last]);'  # r is string literal
bad3 = r'useEffect(() => { setIsAdult(age >= 18); }, [age]);'

## stale closure -> captures old props/state because depedndency array is empty or inaccurate
bad4 = r"""
useEffect(() => {
  const id = setInterval(() => console.log(count), 1000);
  return () => clearInterval(id);
}, []);
"""