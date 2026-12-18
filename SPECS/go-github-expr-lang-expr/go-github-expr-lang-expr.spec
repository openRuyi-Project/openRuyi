# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           expr
%define go_import_path  github.com/expr-lang/expr

Name:           go-github-expr-lang-expr
Version:        1.17.7
Release:        %autorelease
Summary:        Expression evaluator for Go applications
License:        MIT AND BSD-3-Clause AND ISC
URL:            https://github.com/expr-lang/expr
#!RemoteAsset:  sha256:de23862a3431b8e1cda4fefded48d4e9d3e565f42c458b1ff67ddd0a1b3d30d1
Source0:        https://github.com/expr-lang/expr/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# License for the embedded difflib sources.
#!RemoteAsset:  sha256:2eb550be6801c1ea434feba53bf6d12e7c71c90253e0a9de4a4f46cf88b56477
Source1:        https://raw.githubusercontent.com/pmezard/go-difflib/v1.0.0/LICENSE#/LICENSE.difflib
# License for the embedded testify sources.
#!RemoteAsset:  sha256:f8e536c1c7b695810427095dc85f5f80d44ff7c10535e8a9486cf393e2599189
Source2:        https://raw.githubusercontent.com/stretchr/testify/v1.8.4/LICENSE#/LICENSE.testify
# License for the embedded spew sources.
#!RemoteAsset:  sha256:1b93a317849ee09d3d7e4f1d20c2b78ddb230b4becb12d7c224c927b9d470251
Source3:        https://raw.githubusercontent.com/davecgh/go-spew/v1.1.1/LICENSE#/LICENSE.spew
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep vet enabled with current Go format-string checks.
Patch2000:      2000-use-literal-format-strings.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  tzdata
BuildRequires:  go(github.com/bettercap/readline)
BuildRequires:  go(github.com/gdamore/tcell/v2)
BuildRequires:  go(github.com/rivo/tview)

Provides:       go(%{go_import_path}) = %{version}
# The debug module is included from the same upstream release archive.
Provides:       go(%{go_import_path}/debug) = %{version}

Requires:       tzdata
Requires:       go(github.com/bettercap/readline)
Requires:       go(github.com/gdamore/tcell/v2)
Requires:       go(github.com/rivo/tview)

%description
Expr compiles and evaluates expressions against Go values with static type
checking. This package includes the parser, type checker, optimizer,
compiler, virtual machine, debugger and complete public API. The development
REPL and code generators are retained as source helpers.

%prep -a
cp %{SOURCE1} LICENSE.difflib
cp %{SOURCE2} LICENSE.testify
cp %{SOURCE3} LICENSE.spew

%check -a
# Upstream CI also exercises the VM debugger behind this build tag.
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%__go test -v -tags=expr_debug -run '^TestDebugger$' ./vm

%files
%doc README.md
%license LICENSE LICENSE.difflib LICENSE.testify LICENSE.spew
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
