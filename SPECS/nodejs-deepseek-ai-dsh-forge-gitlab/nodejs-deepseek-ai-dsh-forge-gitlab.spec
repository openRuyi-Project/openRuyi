# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-forge-gitlab
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        GitLab provider for the experimental forge registry, read and written through the GitLab CLI on the host
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f2179eb17164f4f264e3043f6f99a78642cad93f6fc5bd84c5f961dfa5a0991e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-forge-gitlab/-/dsh-forge-gitlab-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-forge-gitlab) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(diff) = 9.0.0
BuildRequires:  npm(execa) = 10.2.1
BuildRequires:  npm(p-limit) = 7.3.3
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(diff) = 9.0.0
Requires:       npm(execa) = 10.2.1
Requires:       npm(p-limit) = 7.3.3
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5

%description
GitLab provider for the experimental forge registry, read and written through the GitLab CLI on the host

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-forge-gitlab/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-forge-gitlab/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-forge-gitlab

%changelog
%autochangelog
