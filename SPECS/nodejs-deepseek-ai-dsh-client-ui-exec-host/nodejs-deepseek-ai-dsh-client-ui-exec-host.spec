# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-exec-host
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        New Session option that chooses the execution host and directory the Session's tool calls run on
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:69c6fe0f3f1822d8d44dbe90da3bcc0e3bb48bdae2dd0abdf47a5afaf4939d76
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-exec-host/-/dsh-client-ui-exec-host-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-exec-host) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-exec-host) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-exec-host-ssh) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-exec-host-ssh-config) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs-exec-host) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-exec-host) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-exec-host-ssh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-exec-host-ssh-config) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5

%description
New Session option that chooses the execution host and directory the Session's tool calls run on

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-exec-host/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-exec-host/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-exec-host

%changelog
%autochangelog
