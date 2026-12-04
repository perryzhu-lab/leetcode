# 208. 实现 Trie（前缀树）

## 1. 题目理解

本题要求实现一种用于存储和查找字符串的数据结构——Trie（前缀树）。

需要实现以下四个方法：

| 方法 | 功能 |
|---|---|
| `Trie()` | 初始化前缀树 |
| `insert(word)` | 插入一个单词 |
| `search(word)` | 判断是否存在该完整单词 |
| `startsWith(prefix)` | 判断是否存在以该字符串为前缀的单词 |

其中，`search` 和 `startsWith` 的区别需要重点理解。

例如：

```python
trie = Trie()
trie.insert("apple")

trie.search("apple")    # True
trie.search("app")      # False
trie.startsWith("app")  # True
```

虽然 `"app"` 是 `"apple"` 的前缀，但并没有作为完整单词被插入，因此 `search("app")` 返回 `False`。

如果继续插入 `"app"`，那么 `search("app")` 就会返回 `True`。

## 2. 核心思路

### 2.1 前缀树的基本原理

前缀树是一种树形数据结构，其核心思想是：**具有相同前缀的字符串共享相同的存储路径。**

例如，依次插入 `"apple"`、`"app"` 和 `"apply"`，得到的前缀树如下：

```text
       root
         |
         a
         |
         p
         |
         p ★
         |
         l
        / \
       e   y
       ★   ★
```

其中 `★` 表示完整单词的结束位置。

- `"app"` 和 `"apple"` 共享 `a → p → p` 路径。
- `"apple"` 和 `"apply"` 共享 `a → p → p → l` 路径。
- 插入具有相同前缀的新单词时，只需要创建尚不存在的节点。

根节点不代表任何字符，从根节点到某个节点所经过的字符组成一个字符串。

### 2.2 节点的设计

每个节点需要存储两个属性：

```python
self.children = {}
self.IsWord = False
```

- `children`：使用字典存储字符与对应子节点对象之间的映射关系。
- `IsWord`：布尔变量，表示从根节点到当前节点的路径是否对应一个已经插入的完整单词。

例如，上图中 `l` 节点的 `children` 字典包含两个键，分别为 `"e"` 和 `"y"`，对应的值为各自的子节点对象。

节点本身不需要额外存储字符，因为字符已经记录在父节点的 `children` 字典的键中。

本题直接使用 `Trie` 类表示前缀树中的每个节点，因此根节点与子节点都可以通过 `Trie()` 创建，不需要额外定义节点类。

**注意：完整单词的结束节点不一定是叶子节点。**

例如 `"app"` 对应的结束节点仍然拥有子节点，因为它也是 `"apple"` 和 `"apply"` 的前缀。

### 2.3 插入单词（insert）

首先使用变量 `node` 指向根节点：

```python
node = self
```

然后逐个遍历单词中的字符。

对于当前字符 `ch`，存在两种情况：

- 如果对应的子节点已经存在，直接复用该节点。
- 如果对应的子节点不存在，则创建新节点，并将其存入当前节点的 `children` 字典。

关键操作：

```python
if ch not in node.children:
    new_node = Trie()
    node.children[ch] = new_node
node = node.children[ch]
```

无论是否创建新节点，都需要将 `node` 移动到对应的子节点，因此 `node = node.children[ch]` 必须放在 `if` 外部。

例如，前缀树中已经存在 `"apple"`，现在插入 `"apply"`：

1. 遍历 `a、p、p、l`，发现对应节点均已存在，直接复用。
2. 遍历到 `y`，发现 `l` 节点下不存在 `y` 对应的子节点，创建新节点。
3. 将 `node` 移动到新创建的节点。
4. 遍历结束，将该节点标记为完整单词的结束位置。

```python
node.IsWord = True
```

该操作必须放在 `for` 循环外部，否则会将单词的所有前缀错误地标记为完整单词。

### 2.4 查找完整单词（search）

从根节点出发，逐个遍历待查找单词中的字符。

```python
if ch in node.children:
    node = node.children[ch]
else:
    return False
```

如果某个字符对应的子节点不存在，说明整个单词的路径不存在，直接返回 `False`。

如果成功遍历所有字符，只能说明该单词对应的路径存在，还需要判断最后一个节点是否为完整单词的结束位置。

```python
return node.IsWord
```

例如，前缀树中只插入了 `"apple"`：

| 查找单词 | 路径是否存在 | 结束节点 IsWord | 返回结果 |
|---|---|---|---|
| apple | 是 | True | True |
| app | 是 | False | False |
| apply | 否 | — | False |

### 2.5 查找前缀（startsWith）

遍历过程与 `search` 完全相同。

如果某个字符对应的子节点不存在，直接返回 `False`。

如果成功遍历所有字符，说明该前缀对应的路径存在，可以直接返回：

```python
return True
```

不需要判断 `node.IsWord`，因为前缀不一定是完整单词。

### 2.6 三种操作的区别

三个方法的共同点都是从根节点出发，逐个字符向下移动。

```python
node = node.children[ch]
```

区别在于遇到不存在的子节点时如何处理，以及遍历结束后执行什么操作。

| 方法 | 子节点不存在时 | 遍历结束后 |
|---|---|---|
| `insert` | 创建新节点 | 设置 `node.IsWord = True` |
| `search` | 返回 `False` | 返回 `node.IsWord` |
| `startsWith` | 返回 `False` | 返回 `True` |

## 3. 本题知识点

### 3.1 字典存储子节点

字典（dict）是一种通过键值对存储数据的数据结构，可以通过键直接查找对应的值。

常用操作：

```python
ch in node.children          # 判断键是否存在
ch not in node.children      # 判断键是否不存在
node.children[ch] = new_node # 添加键值对
node.children[ch]            # 获取键对应的值
```

本题使用字符作为键，子节点对象作为值。

相比遍历当前节点的所有子节点，使用字典可以直接通过字符找到对应的子节点，平均查找时间复杂度为 O(1)。

### 3.2 对象的创建与引用

本题中，每个节点都是一个独立的 `Trie` 对象。

创建新节点：

```python
new_node = Trie()
```

不能写成：

```python
new_node = Trie(ch)
```

因为当前定义的 `__init__` 方法没有用于接收字符的参数。

将新节点存入字典：

```python
node.children[ch] = new_node
```

字典中的值引用该子节点对象，从而建立父节点与子节点之间的连接关系。

执行：

```python
node = self
```

表示让局部变量 `node` 引用当前对象，即从根节点开始遍历。

执行：

```python
node = node.children[ch]
```

只是改变 `node` 所引用的对象，并不会修改根节点，也不会删除原有的节点。

通过不断改变 `node` 的引用，实现沿前缀树向下遍历。

### 3.3 直接返回布尔变量

由于 `IsWord` 本身就是布尔类型，因此：

```python
if node.IsWord:
    return True
return False
```

可以直接简化为：

```python
return node.IsWord
```

## 4. 复杂度分析

设单次操作传入的单词或前缀长度为 n。

### 4.1 时间复杂度

| 方法 | 时间复杂度 |
|---|---|
| `Trie()` | O(1) |
| `insert` | O(n) |
| `search` | O(n) |
| `startsWith` | O(n) |

三个主要方法都需要逐个遍历字符串中的字符。

由于字典的查找和插入操作平均时间复杂度为 O(1)，因此三个方法的时间复杂度均为 O(n)。

其中，`search` 和 `startsWith` 在遇到不存在的字符时可以提前结束。

### 4.2 空间复杂度

**insert：O(n)**

最坏情况下，待插入的单词与已有单词不存在公共前缀，需要创建 n 个新节点。

如果存在公共前缀，则可以复用已有节点，减少实际新增的空间。

**search 和 startsWith：O(1)**

查找过程中不创建新节点，也没有使用额外的数组或递归，只需要常数个局部变量。

**整棵前缀树：O(S)**

设所有插入单词的长度之和为 S，最坏情况下需要创建 O(S) 个节点。

由于相同前缀可以共享节点，实际占用的空间可能更少。

## 5. 总结

本题需要掌握前缀树的基本结构以及插入、完整单词查找和前缀查找三种操作。

前缀树的两个核心属性：

- `children`：决定路径如何连接。
- `IsWord`：决定当前路径是否对应一个完整单词。

插入操作负责创建或复用路径，并标记单词的结束位置；查找操作负责判断路径是否存在。

本题最关键的是区分两个概念：

**路径存在，不代表完整单词存在。**

`startsWith` 只需要判断路径是否存在，而 `search` 还需要判断路径结束节点的 `IsWord` 属性。