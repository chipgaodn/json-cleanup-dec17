# Thinking

The judged artifact is a short text, and that text has to be a Node.js
program, so the entry program's whole job is to write that source to
`/output/entry.txt` within the 1,000-character gate. I spent the budget
on the things the brief ranks first: correctness on every named case,
then one-pass efficiency, then plain clarity.

For correctness, the risky cases are duplicates carrying different
data, negative ids, large safe integers, and the empty array. Indexing
records in a map keyed by id and refusing to overwrite an existing key
makes the first occurrence win by construction, and storing the whole
record object means no field can be dropped or rebuilt wrongly. Sorting
with an explicit less/greater comparison instead of subtraction or the
default string order keeps negatives and the extremes of the safe
integer range in true numeric order. An empty input naturally produces
an empty map, an empty list, and `[]` out, with no special case.

For efficiency, one pass builds the index and the built-in sort orders
the survivors, so nothing rescans the input per record. Reading stdin
synchronously in one call is the simplest standard-library option and
avoids chunk-handling code that could only add bugs. Writing the
stringified array with no extra newline or logging keeps stdout exactly
the resulting JSON.

I kept names descriptive and comments tied to the invariants (first
wins, numeric comparison, exact output) rather than narrating each line,
since the brief rewards a structure a maintainer can follow and says
brevity alone earns nothing.
