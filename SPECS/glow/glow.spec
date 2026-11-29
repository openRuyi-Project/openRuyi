# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           glow
%define go_import_path  charm.land/glow/v3

Name:           glow
Version:        3.0.0
Release:        %autorelease
Summary:        Render Markdown on the CLI, with pizzazz
License:        MIT
URL:            https://github.com/charmbracelet/glow
#!RemoteAsset:  sha256:18df6f3c09157021366b8c702b5badba405d37dbb42f132353eb50c1b0d3f464
Source0:        https://github.com/charmbracelet/glow/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/bubbles/v2)
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(charm.land/glamour/v2)
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/caarlos0/env/v11)
BuildRequires:  go(github.com/charmbracelet/log)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/muesli/gitcha)
BuildRequires:  go(github.com/muesli/go-app-paths)
BuildRequires:  go(github.com/muesli/mango-cobra)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/muesli/roff)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(github.com/sahilm/fuzzy)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/viper)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(mvdan.cc/sh/v3)

%description
Glow is a terminal-based Markdown reader designed to discover and render local
and remote Markdown files cleanly on the command line.

%package     -n go-charm-glow-v3
Summary:        Go source for the Glow Markdown reader
BuildArch:      noarch

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(charm.land/bubbles/v2)
Requires:       go(charm.land/bubbletea/v2)
Requires:       go(charm.land/glamour/v2)
Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/caarlos0/env/v11)
Requires:       go(github.com/charmbracelet/log)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/muesli/gitcha)
Requires:       go(github.com/muesli/go-app-paths)
Requires:       go(github.com/muesli/mango-cobra)
Requires:       go(github.com/muesli/reflow)
Requires:       go(github.com/muesli/roff)
Requires:       go(github.com/muesli/termenv)
Requires:       go(github.com/sahilm/fuzzy)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/viper)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(mvdan.cc/sh/v3)

%description -n go-charm-glow-v3
This package contains the Go source code for the charm.land/glow/v3 module.

%prep -a
# Adapt editor.LineNumber call from x/editor v0.1 (uint) to x/editor v0.2 (int).
sed -i 's/editor\.LineNumber(uint(lineno))/editor.LineNumber(lineno)/' ui/editor.go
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

%files -n go-charm-glow-v3
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
