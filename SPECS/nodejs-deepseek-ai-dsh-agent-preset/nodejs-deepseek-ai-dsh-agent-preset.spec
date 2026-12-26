# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-agent-preset
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Declare an Agent capability composition in Cordis YAML
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:52bb8842101d268dfa6fd3204a54481cf5802bfb8d7222e989d84b5251ee6fad
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-agent-preset/-/dsh-agent-preset-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-agent-preset) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-agent-preset-registry) = 0.3.0-rc.5

%description
Declare an Agent capability composition in Cordis YAML

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-agent-preset/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-agent-preset/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-agent-preset

%changelog
%autochangelog
