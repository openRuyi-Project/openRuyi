# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-forge-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental change request panel and worktree option for Sessions in Git repositories
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e50040bda7ab7eec96b852e251658d04eb0987b20f0857d59a02a89db4a09f7b
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-forge-bundle/-/dsh-experimental-forge-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-forge-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-experimental-client-ui-forge) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge-github) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-tool-worktree) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-forge-gitlab) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-client-ui-forge) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-forge-github) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-forge-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-tool-worktree) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-forge-gitlab) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental change request panel and worktree option for Sessions in Git repositories

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-forge-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-forge-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-forge-bundle

%changelog
%autochangelog
