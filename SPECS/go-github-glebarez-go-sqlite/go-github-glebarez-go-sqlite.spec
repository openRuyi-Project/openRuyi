# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-sqlite
%define go_import_path  github.com/glebarez/go-sqlite
# Exclude example/benchmark/fixture-only subtrees with external go.mod scopes.
%define go_test_exclude %{shrink:
    %{go_import_path}/benchmark
}

Name:           go-github-glebarez-go-sqlite
Version:        1.22.0
Release:        %autorelease
Summary:        Go library for github.com/glebarez/go-sqlite
License:        BSD-3-Clause AND blessing
URL:            https://github.com/glebarez/go-sqlite
#!RemoteAsset:  sha256:4e003edc75385376c0c04563df80084815d8881aab24f41fe2f8e00e23788d4e
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestConcurrentProcesses builds modernc.org/sqlite/internal/mptest, which is excluded by go-modernc-sqlite.
BuildOption(check):  -skip '^TestConcurrentProcesses$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(modernc.org/libc)
BuildRequires:  go(modernc.org/mathutil)
BuildRequires:  go(modernc.org/sqlite)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/pprof)
Requires:       go(golang.org/x/sys)
Requires:       go(modernc.org/libc)
Requires:       go(modernc.org/mathutil)
Requires:       go(modernc.org/sqlite)

%description
This package provides the Go library source for github.com/glebarez/go-sqlite.

%prep -a
# Fix bindBlob on nil []byte (modernc.org/libc malloc(0) returns non-NULL pointer, binding empty blob instead of NULL).
sed -i 's|if value != nil && len(value) == 0 {|if value == nil { return c.bindNull(pstmt, idx1) }\n\tif len(value) == 0 {|' sqlite.go
# Drop canonical import comment forcing "modernc.org/sqlite" instead of fork GOPATH path.
sed -i 's| // import "modernc.org/sqlite"||g' *.go
# Disable benchmark-only MutexCounters/MutexEnterCallers calls removed in newer modernc.org/sqlite/lib.
sed -i '/sqlite3\.Mutex/s|^|// |' all_test.go

%files
%doc AUTHORS CONTRIBUTORS README.md
%license LICENSE SQLITE-LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
