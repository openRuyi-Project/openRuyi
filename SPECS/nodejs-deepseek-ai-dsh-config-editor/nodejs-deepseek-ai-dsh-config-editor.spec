# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-config-editor
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Persist plugin configuration through profile patches and Loader reconciliation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:42c6c81789a7061935355dac279f7636f50d8884e0f5e740df3e612d70d7c07b
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-config-editor/-/dsh-config-editor-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-config-editor) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5

%description
Persist plugin configuration through profile patches and Loader reconciliation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-config-editor/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-config-editor/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-config-editor

%changelog
%autochangelog
