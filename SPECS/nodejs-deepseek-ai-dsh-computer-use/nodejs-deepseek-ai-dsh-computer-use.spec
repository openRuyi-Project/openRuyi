# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-computer-use
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Exclusive named computer-use provider registration
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2a895e5e6676532a946333a8c579c2e8a410b846613b3787f31d5fd78c64ddb3
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-computer-use/-/dsh-computer-use-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-computer-use) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Exclusive named computer-use provider registration

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-computer-use/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-computer-use/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-computer-use

%changelog
%autochangelog
