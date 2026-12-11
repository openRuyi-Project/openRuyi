# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           nilnil
%define go_import_path  github.com/Antonboom/nilnil

Name:           nilnil
Version:        1.1.2
Release:        %autorelease
Summary:        Find ambiguous nil value and nil error returns in Go
License:        MIT
URL:            https://github.com/Antonboom/nilnil
#!RemoteAsset:  sha256:8de149dbf3cf2d9576cd943672a061c154af152bfe30970fc532e4ea28bf9283
Source0:        https://github.com/Antonboom/nilnil/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/tools)

# The analysis driver invokes go to load and type-check target packages.
Requires:       go

%description
nilnil finds Go functions that return an invalid value together with
a nil error. It provides configurable checks for different return types.

%package     -n go-github-antonboom-nilnil
Summary:        Go source for nilnil
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/tools)

%description -n go-github-antonboom-nilnil
This package contains the complete nilnil analyzer and command sources.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -o %{_builddir}/nilnil .

%install
install -D -m 0755 %{_builddir}/nilnil %{buildroot}%{_bindir}/nilnil
%buildsystem_golangmodules_install

%check -a
# Validate both command-line and go vet operation on an offline module.
export GO111MODULE=on GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
mkdir -p %{_builddir}/nilnil-smoke/good %{_builddir}/nilnil-smoke/bad
cd %{_builddir}/nilnil-smoke
cat > go.mod <<'EOF'
module example.org/nilnil-smoke

go 1.25
EOF
cat > good/sample.go <<'EOF'
package smoke
func value() (*int, error) { return new(int), nil }
EOF
cat > bad/sample.go <<'EOF'
package smoke
func value() (*int, error) { return nil, nil }
EOF
%{buildroot}%{_bindir}/nilnil ./good
if %{buildroot}%{_bindir}/nilnil ./bad > diagnostics 2>&1; then
    exit 1
else
    test "$?" = 3
fi
grep -F "use a sentinel error instead" diagnostics
%__go vet -vettool=%{buildroot}%{_bindir}/nilnil ./good
if %__go vet -vettool=%{buildroot}%{_bindir}/nilnil ./bad > vet-diagnostics 2>&1; then
    exit 1
else
    test "$?" = 1
fi
grep -F "use a sentinel error instead" vet-diagnostics

%files
%doc README.md
%license LICENSE
%{_bindir}/nilnil

%files -n go-github-antonboom-nilnil
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
