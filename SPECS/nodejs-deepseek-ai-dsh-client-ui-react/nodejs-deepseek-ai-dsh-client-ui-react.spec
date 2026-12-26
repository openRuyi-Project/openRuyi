# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-react
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        React, React DOM, and TanStack Virtual, provided to the browser module table by one replaceable row
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:880efab34960623ef7ead5429740b49ec2acb54d04887a3d604333eb93d35582
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-react/-/dsh-client-ui-react-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-react) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
React, React DOM, and TanStack Virtual, provided to the browser module table by one replaceable row

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-react/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-react/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-react

%changelog
%autochangelog
