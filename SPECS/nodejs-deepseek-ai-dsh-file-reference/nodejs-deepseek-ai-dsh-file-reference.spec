# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-file-reference
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        File-reference discovery contract and shared @file grammar
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:69d01e17cb51a2402d09ec090bd115ff979b8a59f66fd92382be31830489f8b1
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-file-reference/-/dsh-file-reference-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-file-reference) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
File-reference discovery contract and shared @file grammar

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-file-reference/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-file-reference/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-file-reference

%changelog
%autochangelog
