# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           crypto11
%define go_import_path  github.com/ThalesGroup/crypto11

Name:           go-github-thalesgroup-crypto11
Version:        1.5.0
Release:        %autorelease
Summary:        PKCS 11 cryptographic interfaces for Go
License:        MIT
URL:            https://github.com/ThalesGroup/crypto11
#!RemoteAsset:  sha256:f497c50f69df98a54b5c6bd6c0da98b78847314fec7ed3acb62701eafef68fbf
Source0:        https://github.com/ThalesGroup/crypto11/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: check token configuration before using the context
Patch2000:      2000-check-token-configuration-error.patch
# Update key lookup assertions and close test contexts.
Patch2001:      2001-align-key-lookup-tests-and-close-contexts.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  softhsm
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/miekg/pkcs11)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/thales-e-security/pool)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
Crypto11 implements Go's cryptographic interfaces using PKCS 11 devices
for key storage, signing, encryption, and random number generation.

%check -p
# Exercise PKCS 11 operations with an isolated software token.
mkdir -p %{_builddir}/crypto11-tokens
export SOFTHSM2_CONF="%{_builddir}/crypto11-softhsm.conf"
cat > "$SOFTHSM2_CONF" <<EOF
directories.tokendir = %{_builddir}/crypto11-tokens
objectstore.backend = file
EOF
softhsm2-util --init-token --free --label token1 --so-pin test-so-pin --pin mypin
softhsm2-util --init-token --free --label token2 --so-pin test-so-pin --pin mypin
# Locate the native module even though this source RPM is noarch.
softhsm_module=$(rpm -ql softhsm | grep '/pkcs11/libsofthsm2.so$')
test -f "$softhsm_module"
cat > config <<EOF
{"Path":"$softhsm_module","TokenLabel":"token1","Pin":"mypin"}
EOF

%files
%doc README.md
%license LICENCE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
