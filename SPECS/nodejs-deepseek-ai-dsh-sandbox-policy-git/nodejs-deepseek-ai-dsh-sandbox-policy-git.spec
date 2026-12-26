# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-sandbox-policy-git
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Grants a Session that works in a linked Git worktree write access to its repository's Git directory
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7ddb7ef49bf67316510f4b79423becdb339ecbf017f8cd11f18e79641cac754a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-sandbox-policy-git/-/dsh-sandbox-policy-git-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-sandbox-policy-git) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-working-directory) = 0.3.0-rc.5

%description
Grants a Session that works in a linked Git worktree write access to its repository's Git directory

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-policy-git/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-policy-git/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-policy-git

%changelog
%autochangelog
