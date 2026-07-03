# Tugas Proyek Akhir - Representasi Tahapan Kompilasi

## Konstruksi yang dipilih
Perulangan **while**.

## Grammar (BNF)

```
<while_stmt> ::= "while" "(" <condition> ")" "{" <assignment> "}"
<condition> ::= <identifier> "<" <number>
<assignment> ::= <identifier> "=" <identifier> "+" <number> ";"
```

## Tahapan

### 1. Analisis Leksikal
Program memecah source code menjadi token menggunakan Regular Expression.

### 2. Analisis Sintaksis
Program membentuk AST sederhana berbentuk dictionary Python.

### 3. Analisis Semantik
Melakukan pengecekan bahwa identifier valid.

### 4. Three Address Code (TAC)

Contoh:

```
L1:
ifFalse x < 10 goto L2
t1 = x + 1
x = t1
goto L1
L2:
```

## Cara Menjalankan

```
python compiler.py
```

## Contoh Input

```
while ( x < 10 ) { x = x + 1 ; }
```
