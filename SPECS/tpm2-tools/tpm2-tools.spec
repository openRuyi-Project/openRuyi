# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# LTO inlines internal libcommon helpers and bypasses -Wl,--wrap= in cmocka unit tests.
%global _lto_cflags %{nil}

# Bypass Makefile.am's !HAVE_PANDOC dist guard on `check:` because prebuilt
# manpages are already bundled in the release tarball.
%define _test_target check-am

Name:           tpm2-tools
Version:        5.8
Release:        %autorelease
Summary:        Command-line tools for TPM 2.0
License:        BSD-3-Clause
URL:            https://github.com/tpm2-software/tpm2-tools
#!RemoteAsset:  sha256:1cb73185cae814b4e15c7c2d0b22642d640faf48775f4156a1fd92edf84bef73
Source0:        %{url}/releases/download/%{version}/tpm2-tools-%{version}.tar.gz
BuildSystem:    autotools

# Backport OpenSSL 4.1 compatibility fix; https://github.com/tpm2-software/tpm2-tools/commit/c2b2c4e5cdc5bbc61779eb4271d5c317efb8c067
Patch1000:      1000-lib-object-h-include-openssl-err-h.patch
# Backport FILE mocking fix for FORTIFY_SOURCE; https://github.com/tpm2-software/tpm2-tools/commit/bb45fa9a51a9ed1c2389b892d626022339e85b01
Patch1001:      1001-ci-test-avoid-undefined-behavior-in-file-mocking.patch
# Backport FAPI DigestAndSign detection and awk fix (excluding .ci/docker.run absent from tarball); https://github.com/tpm2-software/tpm2-tools/commit/b50562865b56337bad5f87b6b36e3487af39b817
Patch1002:      1002-fapi-test-fix-fapi-verify-sign-sh.patch

# Use distribution hardening flags instead of upstream's -shared/-pie combo.
BuildOption(conf):  --disable-hardening
BuildOption(conf):  --enable-fapi
BuildOption(conf):  --enable-unit
BuildOption(conf):  --with-efivar
BuildOption(conf):  --with-bashcompdir=%{bash_completions_dir}

BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  bc
BuildRequires:  curl
BuildRequires:  dbus-tools
BuildRequires:  expect
BuildRequires:  iproute2
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  openssl
BuildRequires:  perl
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  pkgconfig(efivar)
BuildRequires:  pkgconfig(libcrypto) >= 1.1.0
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(tss2-esys) >= 4.0.0
BuildRequires:  pkgconfig(tss2-fapi) >= 3.0
BuildRequires:  pkgconfig(tss2-mu)
BuildRequires:  pkgconfig(tss2-rc)
BuildRequires:  pkgconfig(tss2-sys)
BuildRequires:  pkgconfig(tss2-tctildr)
BuildRequires:  python-pyyaml
BuildRequires:  swtpm
BuildRequires:  tpm2-abrmd
BuildRequires:  xxd

%description
tpm2-tools provides the command-line tools for Trusted Platform Module (TPM)
2.0 devices based on the tpm2-tss software stack, including low-level tpm2_*
utilities and Feature API (FAPI) tss2_* commands.

%prep -a
# Upstream bootstrap generates *_ecc.sh from the RSA scripts when creating the
# release tarball; regenerate fapi-sign-verify_ecc.sh so Patch1002 applies to it
# as well, and place the temporary link-check binary in $TEMP_DIR to avoid races.
sed -i -e 's|/tmp/check-fapi|$TEMP_DIR/check-fapi|g' test/integration/fapi/fapi-sign-verify.sh
cp -f test/integration/fapi/fapi-sign-verify.sh test/integration/fapi/fapi-sign-verify_ecc.sh
sed -i -e 's/CRYPTO_PROFILE="RSA"/CRYPTO_PROFILE="ECC"/g' test/integration/fapi/fapi-sign-verify_ecc.sh

%conf -p
autoreconf -fiv

%check -p
# Stage eventlog YAML fixtures matching the installed efivar version before check-am.
%make_build prepare-check

%files
%doc docs/CHANGELOG.md README.md
%license docs/LICENSE
%{_bindir}/tpm2
%{_bindir}/tpm2_*
%{_bindir}/tss2
%{_bindir}/tss2_*
%{_mandir}/man1/tpm2*.1*
%{_mandir}/man1/tss2_*.1*
%{bash_completions_dir}/tpm2
%{bash_completions_dir}/tpm2_completion.bash
%{bash_completions_dir}/tss2
%{bash_completions_dir}/tss2_*

%changelog
%autochangelog
