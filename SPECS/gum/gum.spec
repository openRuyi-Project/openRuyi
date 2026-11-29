# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gum
%define go_import_path  charm.land/gum/v2

Name:           gum
Version:        2.0.2
Release:        %autorelease
Summary:        A tool for glamorous shell scripts
License:        MIT
URL:            https://github.com/charmbracelet/gum
#!RemoteAsset:  sha256:06403707671e9b2af386640d8b9f6079efc0aadf77e8f6b091bd191fe16c1264
Source0:        https://github.com/charmbracelet/gum/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/bubbles/v2)
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(charm.land/glamour/v2)
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(charm.land/log/v2)
BuildRequires:  go(github.com/Masterminds/semver/v3)
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(github.com/alecthomas/mango-kong)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/muesli/roff)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/sahilm/fuzzy)
BuildRequires:  go(golang.org/x/text)

%description
Gum provides highly configurable, ready-to-use interactive utilities for shell
scripts, including prompts, filters, tables, spinners, and styled text output.

%package     -n go-charm-gum-v2
Summary:        Go source for the Gum shell scripting utility
BuildArch:      noarch

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(charm.land/bubbles/v2)
Requires:       go(charm.land/bubbletea/v2)
Requires:       go(charm.land/glamour/v2)
Requires:       go(charm.land/lipgloss/v2)
Requires:       go(charm.land/log/v2)
Requires:       go(github.com/Masterminds/semver/v3)
Requires:       go(github.com/alecthomas/kong)
Requires:       go(github.com/alecthomas/mango-kong)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/muesli/roff)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/sahilm/fuzzy)
Requires:       go(golang.org/x/text)

%description -n go-charm-gum-v2
This package contains the Go source code for the charm.land/gum/v2 module.

%prep -a
%go_prep

%build -a
%go_common
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
cd %{_builddir}/go/src/%{go_import_path}
%__go build %{go_build_flags_default} -ldflags "-X main.Version=%{version}" -o %{_builddir}/%{_name} .

%install -a
install -D -m 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/%{_name}
install -d %{buildroot}%{_mandir}/man1
%{_builddir}/%{_name} man > %{buildroot}%{_mandir}/man1/%{_name}.1
install -d %{buildroot}%{_datadir}/bash-completion/completions
%{_builddir}/%{_name} completion bash > %{buildroot}%{_datadir}/bash-completion/completions/%{_name}
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
%{_builddir}/%{_name} completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/%{_name}.fish
install -d %{buildroot}%{_datadir}/zsh/site-functions
%{_builddir}/%{_name} completion zsh > %{buildroot}%{_datadir}/zsh/site-functions/_%{_name}

%check -p
%{buildroot}%{_bindir}/%{_name} --version

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}
%{_mandir}/man1/%{_name}.1*
%{_datadir}/bash-completion/completions/%{_name}
%{_datadir}/fish/vendor_completions.d/%{_name}.fish
%{_datadir}/zsh/site-functions/_%{_name}

%files -n go-charm-gum-v2
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
