# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cli
%define go_import_path  github.com/cli/cli/v2

Name:           gh
Version:        2.106.0
Release:        %autorelease
Summary:        GitHub's official command-line tool
License:        MIT
URL:            https://cli.github.com
#!RemoteAsset:  sha256:ffbaa7f4ba49ca7755ad29c4c92ae28046a969c47476a2218e3ae30183f81346
Source0:        https://github.com/cli/cli/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  git
BuildRequires:  tzdata
BuildRequires:  go(charm.land/bubbles/v2)
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(charm.land/glamour/v2)
BuildRequires:  go(charm.land/huh/v2)
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/AlecAivazis/survey/v2)
BuildRequires:  go(github.com/MakeNowJust/heredoc)
BuildRequires:  go(github.com/Netflix/go-expect)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/briandowns/spinner)
BuildRequires:  go(github.com/cenkalti/backoff/v4)
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/cli/go-gh/v2)
BuildRequires:  go(github.com/cli/oauth)
BuildRequires:  go(github.com/cli/safeexec)
BuildRequires:  go(github.com/cpuguy83/go-md2man/v2)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/digitorus/timestamp)
BuildRequires:  go(github.com/distribution/reference)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-containerregistry)
BuildRequires:  go(github.com/google/shlex)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/hashicorp/go-version)
BuildRequires:  go(github.com/hinshun/vt10x)
BuildRequires:  go(github.com/in-toto/attestation)
BuildRequires:  go(github.com/joho/godotenv)
BuildRequires:  go(github.com/kballard/go-shellquote)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mgutz/ansi)
BuildRequires:  go(github.com/microsoft/dev-tunnels)
BuildRequires:  go(github.com/muhammadmuzzammil1998/jsonc)
BuildRequires:  go(github.com/opentracing/opentracing-go)
BuildRequires:  go(github.com/shurcooL/githubv4)
BuildRequires:  go(github.com/sigstore/protobuf-specs)
BuildRequires:  go(github.com/sigstore/sigstore-go)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/theupdateframework/go-tuf/v2)
BuildRequires:  go(github.com/twitchtv/twirp)
BuildRequires:  go(github.com/yuin/goldmark)
BuildRequires:  go(github.com/zalando/go-keyring)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/h2non/gock.v1)

Requires:       git
Requires:       ncurses
Requires:       openssh-clients

%description
gh is GitHub's official command-line tool. It brings pull requests, issues,
GitHub Actions, releases, gists, attestations, and other GitHub concepts to
the terminal next to where you are already working with git and code.

%package     -n go-github-cli-cli-v2
Summary:        Go source for the GitHub CLI module
BuildArch:      noarch

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(charm.land/bubbles/v2)
Requires:       go(charm.land/bubbletea/v2)
Requires:       go(charm.land/glamour/v2)
Requires:       go(charm.land/huh/v2)
Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/AlecAivazis/survey/v2)
Requires:       go(github.com/MakeNowJust/heredoc)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/briandowns/spinner)
Requires:       go(github.com/cenkalti/backoff/v4)
Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/cli/go-gh/v2)
Requires:       go(github.com/cli/oauth)
Requires:       go(github.com/cli/safeexec)
Requires:       go(github.com/cpuguy83/go-md2man/v2)
Requires:       go(github.com/digitorus/timestamp)
Requires:       go(github.com/distribution/reference)
Requires:       go(github.com/gabriel-vasile/mimetype)
Requires:       go(github.com/google/go-containerregistry)
Requires:       go(github.com/google/shlex)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/hashicorp/go-version)
Requires:       go(github.com/in-toto/attestation)
Requires:       go(github.com/joho/godotenv)
Requires:       go(github.com/kballard/go-shellquote)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/mgutz/ansi)
Requires:       go(github.com/microsoft/dev-tunnels)
Requires:       go(github.com/muhammadmuzzammil1998/jsonc)
Requires:       go(github.com/opentracing/opentracing-go)
Requires:       go(github.com/shurcooL/githubv4)
Requires:       go(github.com/sigstore/protobuf-specs)
Requires:       go(github.com/sigstore/sigstore-go)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/theupdateframework/go-tuf/v2)
Requires:       go(github.com/twitchtv/twirp)
Requires:       go(github.com/yuin/goldmark)
Requires:       go(github.com/zalando/go-keyring)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description -n go-github-cli-cli-v2
This package contains the reusable Go source tree for github.com/cli/cli/v2.

%prep -a
rm -rf .devcontainer .experiments .github acceptance build docs evals script skills
%go_prep

%build -a
%go_common
export GOFLAGS="-buildmode=pie -trimpath"
cd %{_builddir}/go/src/%{go_import_path}
%__go build %{go_build_flags_default} -ldflags "-X %{go_import_path}/internal/build.Version=v%{version}" -o %{_builddir}/gh ./cmd/gh
%__go build %{go_build_flags_default} -o %{_builddir}/gen-docs ./cmd/gen-docs

%install -a
install -D -m 0755 %{_builddir}/gh %{buildroot}%{_bindir}/gh
install -d %{buildroot}%{_mandir}/man1
%{_builddir}/gen-docs --man-page --doc-path %{buildroot}%{_mandir}/man1
install -d %{buildroot}%{bash_completions_dir} %{buildroot}%{zsh_completions_dir} %{buildroot}%{fish_completions_dir}
%{_builddir}/gh completion -s bash > %{buildroot}%{bash_completions_dir}/gh
%{_builddir}/gh completion -s zsh > %{buildroot}%{zsh_completions_dir}/_gh
%{_builddir}/gh completion -s fish > %{buildroot}%{fish_completions_dir}/gh.fish

%check -p
%{buildroot}%{_bindir}/gh --version

%files
%doc README.md
%license LICENSE
%{_bindir}/gh
%{_mandir}/man1/gh*.1*
%{bash_completions_dir}/gh
%{zsh_completions_dir}/_gh
%{fish_completions_dir}/gh.fish

%files -n go-github-cli-cli-v2
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
