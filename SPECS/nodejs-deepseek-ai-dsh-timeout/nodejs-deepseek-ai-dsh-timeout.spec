# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-timeout
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Zero-dependency timeout/deadline primitive: clampTimeout, deadline, timeoutOf, TimeoutReason (timing + classification only, no termination)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c1bcda3d8d1e072adf2b470fcdb42d275de0945f21594c9f44ad5d34e89144c6
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-timeout/-/dsh-timeout-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Zero-dependency timeout/deadline primitive: clampTimeout, deadline, timeoutOf, TimeoutReason (timing + classification only, no termination)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-timeout/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-timeout/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-timeout

%changelog
%autochangelog
