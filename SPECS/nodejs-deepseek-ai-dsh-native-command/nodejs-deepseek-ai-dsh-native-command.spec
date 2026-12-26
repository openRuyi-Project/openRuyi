# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-native-command
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Host-native command and path-opening utilities with shell-free execution, cancellation, desktop detection, and WSL handoff
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d9392434ed691c27620619f28a5ef63ef5fa31b1751ba158dd444619fb5555f3
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-native-command/-/dsh-native-command-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Host-native command and path-opening utilities with shell-free execution, cancellation, desktop detection, and WSL handoff

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-native-command/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-native-command/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-native-command

%changelog
%autochangelog
