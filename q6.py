# Huffman Coding Implementation in Python

import heapq

# Node class for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # For priority queue (min-heap)
    def __lt__(self, other):
        return self.freq < other.freq


# Build Huffman Tree
def build_huffman_tree(char_freq):
    heap = [Node(char, freq) for char, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]  # root


# Generate Huffman Codes
def generate_codes(node, current_code="", codes={}):
    if node is None:
        return

    # Leaf node → assign code
    if node.char is not None:
        codes[node.char] = current_code
        return

    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)

    return codes


# Huffman Coding Main Function
def huffman_coding(text):
    # Step 1: Frequency of characters
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1

    # Step 2: Build tree
    root = build_huffman_tree(freq)

    # Step 3: Extract codes
    codes = generate_codes(root)

    # Step 4: Encode text
    encoded_text = "".join(codes[ch] for ch in text)

    print("Character Frequencies:", freq)
    print("Huffman Codes:", codes)
    print("Encoded Text:", encoded_text)


# -------------------------
# Example Use
# -------------------------
text = "huffman coding algorithm"
huffman_coding(text)
