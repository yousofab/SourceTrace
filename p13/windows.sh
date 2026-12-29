#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp launcher.c strings.c "$tmp"
here=$PWD
cd "$tmp"
# GNU binutils PE backend. Only import libraries are linked.
gcc -m64 -mabi=ms -mno-red-zone -fshort-wchar -fno-stack-protector -ffreestanding -mcmodel=large -fno-pic -fno-asynchronous-unwind-tables -Os -c launcher.c -o launcher.o
objcopy -R .comment -R .note.GNU-stack -O pe-x86-64 launcher.o main.obj
gcc -fshort-wchar -c strings.c -o data.o
objcopy -j .data -j .bss -O pe-x86-64 data.o data.obj
for dll in kernel32 shell32 user32; do
 case "$dll" in
 kernel32) names="GetModuleFileNameW ExitProcess";;
 shell32) names=ShellExecuteW;;
 user32) names=MessageBoxW;;
 esac
 printf 'LIBRARY %s.dll\nEXPORTS\n' "$dll" > "$dll.def"
 for name in $names; do echo "$name" >> "$dll.def"; done
 for name in $names; do echo "void $name(void){}"; done | gcc -x c -c -o stub.o -
 objcopy -j .text -O pe-x86-64 stub.o stub.obj
 ld -mi386pep --dll --no-insert-timestamp --out-implib "$dll.a" -o "$dll.dll" "$dll.def" stub.obj
done
ld -mi386pep --no-insert-timestamp --image-base 0x400000 --subsystem windows -e start -s -o "$here/SourceTrace13.exe" main.obj data.obj *.a
