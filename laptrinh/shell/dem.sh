#!/bin/bash

echo "Nhap tu can tim:"
read tu

grep -oi "$tu" Linux/baiso2/tonghop.csv | wc -l
