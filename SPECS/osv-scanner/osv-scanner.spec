# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           osv-scanner
%define go_import_path  github.com/google/osv-scanner
# Exclude fixture/example/integration subtrees with separate go.mod files.
%define go_test_exclude %{shrink:
    %{go_import_path}/cmd/osv-scanner/fixtures/call-analysis-go-project
    %{go_import_path}/cmd/osv-scanner/fixtures/go-project
    %{go_import_path}/cmd/osv-scanner/fixtures/go-project/nested
    %{go_import_path}/internal/image/fixtures/package-tracing-fixture
    %{go_import_path}/internal/sourceanalysis/integration/fixtures-go/test-project
    %{go_import_path}/scripts/generate_mock_resolution_universe
}
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/cmd/osv-scanner/fixtures/*
    %{go_import_path}/internal/image/fixtures/*
    %{go_import_path}/internal/sourceanalysis/integration/*
}

Name:           osv-scanner
Version:        1.9.2
Release:        %autorelease
Summary:        Vulnerability scanner written in Go using the OSV database
License:        Apache-2.0
URL:            https://github.com/google/osv-scanner
#!RemoteAsset:  sha256:e2b62d114102eb9903e7ed110f69560bbf91b57c3163a256f532ab26dde45a49
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

# Table output passes dynamic format args to SetTitle; Test_runGovulncheck loads
# external ipfs/go-bitfield fixture; CLI TestRun*/TestRunCallAnalysis E2E suites
# query live api.osv.dev/deps.dev/Maven/GCP DB endpoints unavailable offline.
BuildOption(check):  -vet=off -skip '^TestRun$|^TestRunCallAnalysis$|^TestRun_(Licenses|Update|Fix|MavenTransitive|GithubActions|LockfileWithExplicitParseAs|SubCommands|LocalDatabases)$|^Test_runGovulncheck$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  tzdata
BuildRequires:  go(deps.dev/api/v3)
BuildRequires:  go(deps.dev/util/maven)
BuildRequires:  go(deps.dev/util/resolve)
BuildRequires:  go(deps.dev/util/semver)
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/CycloneDX/cyclonedx-go)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/glamour)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/dghubble/trie)
BuildRequires:  go(github.com/gkampitakis/go-snaps)
BuildRequires:  go(github.com/go-git/go-billy/v5)
BuildRequires:  go(github.com/go-git/go-git/v5)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/ianlancetaylor/demangle)
BuildRequires:  go(github.com/jedib0t/go-pretty/v6)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/owenrumney/go-sarif/v2)
BuildRequires:  go(github.com/package-url/packageurl-go)
BuildRequires:  go(github.com/pandatix/go-cvss)
BuildRequires:  go(github.com/spdx/tools-golang)
BuildRequires:  go(github.com/tidwall/gjson)
BuildRequires:  go(github.com/tidwall/pretty)
BuildRequires:  go(github.com/tidwall/sjson)
BuildRequires:  go(github.com/urfave/cli/v2)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/vuln)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(gopkg.in/yaml.v3)

%description
OSV-Scanner provides an officially supported frontend to the OSV vulnerability
database for matching project dependencies against known vulnerabilities.

%package     -n go-github-google-osv-scanner
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(deps.dev/api/v3)
Requires:       go(deps.dev/util/maven)
Requires:       go(deps.dev/util/resolve)
Requires:       go(deps.dev/util/semver)
Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/CycloneDX/cyclonedx-go)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/glamour)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/dghubble/trie)
Requires:       go(github.com/go-git/go-billy/v5)
Requires:       go(github.com/go-git/go-git/v5)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/ianlancetaylor/demangle)
Requires:       go(github.com/jedib0t/go-pretty/v6)
Requires:       go(github.com/muesli/reflow)
Requires:       go(github.com/owenrumney/go-sarif/v2)
Requires:       go(github.com/package-url/packageurl-go)
Requires:       go(github.com/pandatix/go-cvss)
Requires:       go(github.com/spdx/tools-golang)
Requires:       go(github.com/tidwall/gjson)
Requires:       go(github.com/tidwall/pretty)
Requires:       go(github.com/tidwall/sjson)
Requires:       go(github.com/urfave/cli/v2)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/mod)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/vuln)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/ini.v1)
Requires:       go(gopkg.in/yaml.v3)

%description -n go-github-google-osv-scanner
This package provides the reusable Go library source for
github.com/google/osv-scanner.

%prep -a
%go_prep

%build
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} build -o %{_builddir}/%{_name} ./cmd/%{_name}

%install
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
%buildsystem_golangmodules_install
# Remove binary ELF test fixtures from shipped noarch package while keeping them for %check.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/internal/sourceanalysis/fixtures-rust/objs
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/pkg/lockfile/fixtures/go/binaries

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-google-osv-scanner
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
