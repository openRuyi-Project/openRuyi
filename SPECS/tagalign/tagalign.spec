# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tagalign
%define go_import_path  github.com/4meepo/tagalign

Name:           tagalign
Version:        1.4.4
Release:        %autorelease
Summary:        Align and sort Go structure tags
License:        MIT
URL:            https://github.com/4meepo/tagalign
#!RemoteAsset:  sha256:f128fd09b28f75cdb9986aef6d21967b127cfd08e44dad690feec0f3cdc936c4
Source0:        https://github.com/4meepo/tagalign/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alfatraining/structtag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/tools)

# The analyzer invokes go through x/tools to load target packages.
Requires:       go

%description
tagalign checks alignment and ordering of structure tags and can apply fixes.

%package     -n go-github-4meepo-tagalign
Summary:        Go source for tagalign
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/alfatraining/structtag)
Requires:       go(golang.org/x/tools)

%description -n go-github-4meepo-tagalign
This package contains the complete tagalign library, command and test sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/tagalign ./cmd/tagalign

%install
install -D -m 0755 %{_builddir}/tagalign %{buildroot}%{_bindir}/tagalign
%buildsystem_golangmodules_install

%check -a
# Exercise the installed command with accepted and rejected input offline.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/tagalign-smoke/good %{_builddir}/tagalign-smoke/bad
cd %{_builddir}/tagalign-smoke
cat > go.mod <<'EOF'
module example.org/tagalign-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
type Row struct {
 A int `json:"a"    yaml:"a"`
 BB int `json:"long" yaml:"b"`
}
EOF
cat > bad/sample.go <<'EOF'
package smoke
type Row struct {
 A int `json:"a" yaml:"a"`
 BB int `json:"long" yaml:"b"`
}
EOF
%{buildroot}%{_bindir}/tagalign ./good
if %{buildroot}%{_bindir}/tagalign ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F 'tag is not aligned' diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/tagalign ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/tagalign ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F 'tag is not aligned' diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/tagalign

%files -n go-github-4meepo-tagalign
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
