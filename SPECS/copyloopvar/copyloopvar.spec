# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           copyloopvar
%define go_import_path  github.com/karamaru-alpha/copyloopvar

Name:           copyloopvar
Version:        1.2.2
Release:        %autorelease
Summary:        Find redundant Go loop variable copies
License:        MIT
URL:            https://github.com/karamaru-alpha/copyloopvar
#!RemoteAsset:  sha256:b759029172b7599ad9092278cc6b506ada773f150ba8b2062f5fb134f83472b4
Source0:        https://github.com/karamaru-alpha/copyloopvar/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
copyloopvar finds loop variable copies made unnecessary by Go 1.22
loop semantics. It can report and suggest fixes through go vet.

%package     -n go-github-karamaru-alpha-copyloopvar
Summary:        Go source for copyloopvar
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-karamaru-alpha-copyloopvar
This package contains the complete copyloopvar analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/copyloopvar ./cmd/copyloopvar

%install
install -D -m 0755 %{_builddir}/copyloopvar %{buildroot}%{_bindir}/copyloopvar
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/copyloopvar-smoke/good %{_builddir}/copyloopvar-smoke/bad
cd %{_builddir}/copyloopvar-smoke
cat > go.mod <<'EOF'
module example.org/copyloopvar-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func values() {
 for _, v := range []int{1, 2} { _ = v }
}
EOF
cat > bad/sample.go <<'EOF'
package smoke
func values() {
 for _, v := range []int{1, 2} {
  v := v
  _ = v
 }
}
EOF
%{buildroot}%{_bindir}/copyloopvar ./good
if %{buildroot}%{_bindir}/copyloopvar ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "can be deleted (Go 1.22+)" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/copyloopvar ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/copyloopvar ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "can be deleted (Go 1.22+)" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/copyloopvar

%files -n go-github-karamaru-alpha-copyloopvar
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
