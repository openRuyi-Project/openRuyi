# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

"""Build the two embedded EFI applications from systemd's freestanding sources.

The file lists and flags follow systemd 261.1 src/boot/meson.build. Clang's
builtin headers suffice; no host C library or cross sysroot is linked.
"""
import argparse
import pathlib
import re
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument('source', type=pathlib.Path)
parser.add_argument('output', type=pathlib.Path)
parser.add_argument('--compile-only', action='store_true')
args = parser.parse_args()
source = args.source.resolve()
output = args.output.resolve()
output.mkdir(parents=True, exist_ok=True)

def file_list(folder, variable):
    meson = (source / folder / 'meson.build').read_text()
    match = re.search(r'^' + variable + r' = files\((.*?)^\)', meson, re.M | re.S)
    if match is None:
        raise RuntimeError('Missing upstream source list: ' + variable)
    return [source / folder / name for name in re.findall(r"'([^']+\.c)'", match[1])]

sources = file_list('src/fundamental', 'fundamental_sources')
sources += file_list('src/boot', 'libefi_sources')
sources += file_list('src/boot', 'systemd_boot_sources')
sources += [source / 'src/boot/bcd.c']
resource = subprocess.check_output(['clang', '-print-resource-dir'], text=True).strip()

for cpu, suffix in [('x86_64', 'x64'), ('aarch64', 'aa64')]:
    build = output / cpu
    build.mkdir(exist_ok=True)
    config = '''#define ENABLE_TPM 1
#define PROJECT_VERSION "261"
#define VERSION_TAG "261.1-openruyi"
#define PROJECT_URL "https://systemd.io/"
#define RELATIVE_SOURCE_PATH "."
#define COLOR_NORMAL EFI_TEXT_ATTR(EFI_LIGHTGRAY, EFI_BLACK)
#define COLOR_ENTRY EFI_TEXT_ATTR(EFI_LIGHTGRAY, EFI_BLACK)
#define COLOR_HIGHLIGHT EFI_TEXT_ATTR(EFI_BLACK, EFI_LIGHTGRAY)
#define COLOR_EDIT EFI_TEXT_ATTR(EFI_BLACK, EFI_LIGHTGRAY)
'''
    for name in ['ALLOC_SIZE', 'FALLTHROUGH', 'RETAIN', 'NO_REORDER']:
        config += '#define HAVE_ATTRIBUTE_' + name + ' __has_attribute(' + name.lower() + ')\n'
    (build / 'efi-config.h').write_text(config)
    (build / 'version.h').write_text('#define GIT_VERSION VERSION_TAG\n')
    flags = ['clang', '--target=' + cpu + '-linux-gnu', '-std=gnu2x', '-O2',
             '-DSD_BOOT=1', '-DEFI_MACHINE_TYPE_NAME="' + suffix + '"',
             '-ffreestanding', '-fno-strict-aliasing', '-fshort-wchar',
             '-fno-stack-protector', '-fno-asynchronous-unwind-tables',
             '-fno-exceptions', '-fno-unwind-tables', '-fno-sanitize=all',
             '-fvisibility=hidden', '-fPIE', '-mgeneral-regs-only', '-nostdinc',
             '-isystem', resource + '/include', '-I', str(build),
             '-I', str(source / 'src/boot'), '-I', str(source / 'src/fundamental'),
             '-include', str(build / 'efi-config.h')]
    if cpu == 'x86_64':
        flags += ['-mno-red-zone', '-march=x86-64']
    objects = []
    for i, path in enumerate(sources):
        obj = build / (str(i) + '-' + path.stem + '.o')
        subprocess.run(flags + ['-c', str(path), '-o', str(obj)], check=True)
        objects.append(str(obj))
    if args.compile_only:
        print(cpu, len(objects), 'source files compiled', flush=True)
        continue
    elf = build / ('systemd-boot' + suffix + '.elf')
    subprocess.run(['clang', '--target=' + cpu + '-linux-gnu', '-fuse-ld=lld',
                    '-nostdlib', '-static-pie', '-Wl,--entry=efi_main,--fatal-warnings',
                    '-Wl,-static,-pie,--no-dynamic-linker,-z,text',
                    '-Wl,-z,common-page-size=4096,-z,max-page-size=4096',
                    '-Wl,-z,noexecstack,-z,relro,-z,separate-code',
                    *objects, '-o', str(elf)], check=True)
    efi = output / ('systemd-boot' + suffix + '.efi')
    subprocess.run([sys.executable, str(source / 'tools/elf2efi.py'),
                    '--version-major=261', '--version-minor=1', '--efi-major=1',
                    '--efi-minor=1', '--subsystem=10', '--minimum-sections=0',
                    '--copy-sections=.sbat,.sdmagic,.osrel', str(elf), str(efi)], check=True)
    subprocess.run([sys.executable, str(source / 'tools/check-efi-alignment.py'), str(efi)], check=True)
