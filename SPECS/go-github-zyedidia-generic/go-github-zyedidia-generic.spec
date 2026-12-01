# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           generic
%define go_import_path  github.com/zyedidia/generic
%define commit_id       4410d2372cb19552738e47dd876b1e3db6243c6c

Name:           go-github-zyedidia-generic
Version:        1.2.2~0.git20230320.4410d23
Release:        %autorelease
Summary:        Go library for github.com/zyedidia/generic
License:        MIT
URL:            https://github.com/zyedidia/generic
#!RemoteAsset:  sha256:8cd1f4d15ad1bbf8c37803b0c6798924e1cd745e787d230b6c8b008024ea8809
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n generic-%{commit_id}
# bimap_test.go uses %q format verb on int key, triggering Go vet.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/segmentio/fasthash)
BuildRequires:  go(golang.org/x/exp)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/segmentio/fasthash)
Requires:       go(golang.org/x/exp)

%description
This package provides the Go library source for github.com/zyedidia/generic.

%prep -a
# Modern x/exp/slices SortFunc/SortStableFunc/IsSortedFunc expect func(a, b E) int instead of bool.
sed -i \
    -e 's#"testing"#"cmp"\n\t"testing"#' \
    -e 's#func(a, b entry) bool { return a.Key < b.Key || (a.Key == b.Key && a.Value < b.Value) }#func(a, b entry) int { return cmp.Or(cmp.Compare(a.Key, b.Key), cmp.Compare(a.Value, b.Value)) }#g' \
    -e 's#func(a, b entry) bool { return a.Key < b.Key }#func(a, b entry) int { return cmp.Compare(a.Key, b.Key) }#g' \
    -e 's#func(a, b association) bool { return a.Key < b.Key }#func(a, b association) int { return cmp.Compare(a.Key, b.Key) }#g' \
    multimap/multimap_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
