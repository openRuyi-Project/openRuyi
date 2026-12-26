# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-command-compact
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Human-facing slash command for explicit session compaction
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9c57d1b10cf43dceb13dbdfb2b93fb21c6d6f39afe823d5cd1406924221c9fd7
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-command-compact/-/dsh-command-compact-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-command-compact) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-commands) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Human-facing slash command for explicit session compaction

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-compact/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-compact/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-command-compact

%changelog
%autochangelog
