# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-exec-host-ssh-config
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Execution hosts contributed from OpenSSH configuration aliases
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:db6cab84e7c807e9e5cf88a790dfd34de3dbaed0f835fe6a09ce6cc95306ac5e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-exec-host-ssh-config/-/dsh-exec-host-ssh-config-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-exec-host-ssh-config) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(ssh-config) = 5.3.0
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-exec-host) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-exec-host-ssh) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(ssh-config) = 5.3.0
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-exec-host-ssh) = 0.3.0-rc.5

%description
Execution hosts contributed from OpenSSH configuration aliases

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host-ssh-config/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host-ssh-config/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host-ssh-config

%changelog
%autochangelog
