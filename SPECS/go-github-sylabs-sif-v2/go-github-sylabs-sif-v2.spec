# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sif
%define go_import_path  github.com/sylabs/sif/v2

Name:           go-github-sylabs-sif-v2
Version:        2.24.0
Release:        %autorelease
Summary:        Go library for github.com/sylabs/sif/v2
License:        BSD-3-Clause
URL:            https://github.com/sylabs/sif
#!RemoteAsset:  sha256:2483fc3a44f0df456810bfdbec17d857b2a76fe68c2cb0ea88c6b60ee1586b8b
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/sebdah/goldie/v2)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)

%description
This package provides the Go library source for github.com/sylabs/sif/v2.

%prep -a
# Hardened sigstore >= 1.10 checks DSSE payloadType before collecting verifier keys.
sed -i \
    -e 's|\t"io"|\t"io"\n\t"strings"|' \
    -e 's|return nil, fmt.Errorf("%w: %w", errDSSEVerifyEnvelopeFailed, err)|if strings.Contains(err.Error(), "unexpected payload type") { return nil, fmt.Errorf("%w: %w", errDSSEUnexpectedPayloadType, err) }\n\t\treturn nil, fmt.Errorf("%w: %w", errDSSEVerifyEnvelopeFailed, err)|' \
    pkg/integrity/dsse.go
sed -i '/name: "CorruptPayloadType"/,/^\t\t},/{/wantKeys:/,/^\t\t\t},/d}' \
    pkg/integrity/dsse_test.go

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
