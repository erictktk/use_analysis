# python 3.8
from tree_sitter_languages import get_language, get_parser

JS = get_language("javascript")        # or "tsx" for TSX
parser = get_parser("javascript")

code = b"""
import React, { useEffect, useState } from 'react';

export default function Counter() {
  const [n, setN] = useState(0);

  useEffect(() => {
    console.log('n changed', n);
  }, [n]);

  return <div className='wrap'><Button onClick={() => setN(n+1)}>+</Button></div>;
}
"""

tree = parser.parse(code)
root = tree.root_node

# Helper to slice source text quickly
def src(node):
    return code[node.start_byte:node.end_byte].decode()

# --- Collect function components (simple: named function declarations) ---
components = []
for n in root.walk():
    node = n.node
    if node.type == "function_declaration":
        name_node = node.child_by_field_name("name")
        if name_node and src(name_node)[0].isupper():
            components.append(src(name_node))

# --- Find useEffect calls ---
use_effects = []
query = JS.query("(call_expression function: (identifier) @fn args:(arguments) @args)")
for node, capname in query.captures(root):
    if capname == "fn" and src(node) == "useEffect":
        call = node.parent
        use_effects.append(src(call))

# --- List JSX opening tags used ---
jsx_tags = []
q_jsx = JS.query("(jsx_opening_element name: (identifier) @tag)")
for node, _ in q_jsx.captures(root):
    jsx_tags.append(src(node))

print("Components:", components)
print("useEffect calls:", use_effects)
print("JSX tags:", sorted(set(jsx_tags)))
